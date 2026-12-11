"""Unit tests for the brute-force login simulator."""

import csv
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import tempfile
import unittest

from full_sim import DEMO_SEQUENCES, run_demo
from login_sim import (
    AttemptLogger,
    BaselineLogin,
    FixedWindowRateLimiter,
    IncreasingDelayPolicy,
    LoginSimulator,
    SimulatedClock,
)

POLICY_NAMES = ("baseline", "fixed-window", "increasing-delay")


class BaselineLoginTests(unittest.TestCase):
    def test_successful_and_failed_logins(self) -> None:
        policy = BaselineLogin("student", "office123")

        failed = policy.submit("student", "wrong")
        wrong_username = policy.submit("intruder", "office123")
        successful = policy.submit("student", "office123")

        self.assertFalse(failed.successful)
        self.assertFalse(wrong_username.successful)
        self.assertTrue(successful.successful)


class PolicyCredentialTests(unittest.TestCase):
    def test_all_policies_require_matching_username_and_password(self) -> None:
        policy_factories = (
            lambda: BaselineLogin("student", "office123"),
            lambda: FixedWindowRateLimiter("student", "office123"),
            lambda: IncreasingDelayPolicy("student", "office123"),
        )

        for create_policy in policy_factories:
            policy = create_policy()
            with self.subTest(policy=policy.name):
                wrong_username = policy.submit("intruder", "office123")
                wrong_password = policy.submit("student", "incorrect")
                valid_credentials = policy.submit("student", "office123")

                self.assertFalse(wrong_username.successful)
                self.assertFalse(wrong_password.successful)
                self.assertTrue(valid_credentials.successful)


class FixedWindowRateLimiterTests(unittest.TestCase):
    def test_blocks_attempts_after_limit(self) -> None:
        policy = FixedWindowRateLimiter(
            "student",
            "office123",
            max_attempts=3,
            window_seconds=10,
        )

        allowed = [
            policy.submit("student", f"wrong-{number}")
            for number in range(1, 4)
        ]
        blocked = policy.submit("student", "office123")

        self.assertTrue(all(not attempt.successful for attempt in allowed))
        self.assertTrue(all(attempt.result != "too many attempts; try again later" for attempt in allowed))
        self.assertFalse(blocked.successful)
        self.assertEqual(blocked.result, "too many attempts; try again later")

    def test_attempt_expires_at_exact_window_boundary(self) -> None:
        clock = SimulatedClock()
        policy = FixedWindowRateLimiter(
            "student",
            "office123",
            max_attempts=3,
            window_seconds=10,
            clock=clock,
        )

        for number in range(3):
            policy.submit("student", f"wrong-{number}")
        clock.advance(9)

        still_blocked = policy.submit("student", "office123")
        self.assertEqual(
            still_blocked.result,
            "too many attempts; try again later",
        )

        clock.advance(1)

        allowed = policy.submit("student", "office123")
        self.assertTrue(allowed.successful)


class IncreasingDelayPolicyTests(unittest.TestCase):
    def test_exponential_delays_after_failures(self) -> None:
        policy = IncreasingDelayPolicy("student", "office123", base_delay=1)

        first = policy.submit("student", "wrong-1")
        second = policy.submit("student", "wrong-2")
        third = policy.submit("student", "wrong-3")

        self.assertEqual(first.wait_seconds, 0)
        self.assertEqual(second.wait_seconds, 1)
        self.assertEqual(third.wait_seconds, 2)
        self.assertEqual(third.timestamp, 3)

    def test_correct_password_after_many_failures(self) -> None:
        policy = IncreasingDelayPolicy("student", "office123", base_delay=1)

        for number in range(5):
            attempt = policy.submit("student", f"wrong-{number}")
            self.assertFalse(attempt.successful)

        successful = policy.submit("student", "office123")
        self.assertTrue(successful.successful)
        self.assertEqual(successful.wait_seconds, 16)


class LoginSimulatorTests(unittest.TestCase):
    def test_empty_guesses_return_empty_results_without_logging(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            log_path = Path(directory) / "attempts.csv"
            logger = AttemptLogger(log_path)
            results = LoginSimulator("student", "office123", logger=logger).run([])

            self.assertEqual(set(results), set(POLICY_NAMES))
            self.assertTrue(all(not attempts for attempts in results.values()))
            self.assertFalse(log_path.exists())

    def test_repeatable_ordered_results(self) -> None:
        guesses = ["123456", "password", "office123"]

        first = LoginSimulator("student", "office123").run(guesses)
        second = LoginSimulator("student", "office123").run(guesses)

        for policy_name in first:
            first_attempts = [
                (attempt.timestamp, attempt.successful, attempt.result)
                for attempt in first[policy_name]
            ]
            second_attempts = [
                (attempt.timestamp, attempt.successful, attempt.result)
                for attempt in second[policy_name]
            ]
            self.assertEqual(first_attempts, second_attempts)


class AttemptLoggerTests(unittest.TestCase):
    def test_repeated_logging_appends_rows_with_one_header(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            log_path = Path(directory) / "attempts.csv"
            logger = AttemptLogger(log_path)
            policy = BaselineLogin("student", "office123", logger=logger)

            policy.submit("student", "wrong")
            policy.submit("student", "office123")

            with log_path.open(newline="", encoding="utf-8") as file:
                rows = list(csv.DictReader(file))

            self.assertEqual(len(rows), 2)
            self.assertEqual([row["successful"] for row in rows], ["False", "True"])
            self.assertEqual(
                set(rows[0]),
                set(AttemptLogger.fields),
            )
            self.assertNotIn("password", rows[0])


class DemoTests(unittest.TestCase):
    def test_displayed_counts_and_elapsed_match_attempts_and_csv(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            log_path = Path(directory) / "demo.csv"
            output = StringIO()
            with redirect_stdout(output):
                run_demo(str(log_path))

            expected_rows = []
            expected_table = {}
            simulator = LoginSimulator("student", "office123")
            for sequence_name, guesses in DEMO_SEQUENCES.items():
                results = simulator.run(guesses)
                for policy_name in POLICY_NAMES:
                    attempts = results[policy_name]
                    successful = next(
                        (attempt for attempt in attempts if attempt.successful),
                        None,
                    )
                    accepted = sum(
                        attempt.result != "too many attempts; try again later"
                        for attempt in attempts
                    )
                    expected_table[(sequence_name, policy_name)] = (
                        len(attempts),
                        accepted,
                        "Yes" if successful else "No",
                        f"{successful.timestamp}s" if successful else "N/A",
                    )
                    expected_rows.extend(
                        {
                            field: str(getattr(attempt, field))
                            for field in AttemptLogger.fields
                        }
                        for attempt in attempts
                    )

            displayed_table = {}
            for line in output.getvalue().splitlines():
                columns = line.split()
                if (
                    len(columns) == 7
                    and " ".join(columns[:2]) in DEMO_SEQUENCES
                    and columns[2] in POLICY_NAMES
                ):
                    displayed_table[(" ".join(columns[:2]), columns[2])] = (
                        int(columns[3]),
                        int(columns[4]),
                        columns[5],
                        columns[6],
                    )

            with log_path.open(newline="", encoding="utf-8") as file:
                logged_rows = list(csv.DictReader(file))

            self.assertEqual(displayed_table, expected_table)
            self.assertEqual(logged_rows, expected_rows)
            self.assertIn("Tradeoff:", output.getvalue())


if __name__ == "__main__":
    unittest.main()

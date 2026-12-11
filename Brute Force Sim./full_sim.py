"""Combine all modules to run a full simulation of the brute force attack."""

from getpass import getpass
import argparse

import login_sim


DEMO_SEQUENCES = {
    "early success": ["office123"],
    "late success": ["123456", "password", "qwerty", "letmein", "office123"],
    "no success": ["123456", "password", "qwerty", "letmein", "admin"],
}


def interactive_login(
    username: str,
    password: str,
    logger: login_sim.AttemptLogger | None = None,
) -> None:
    """Single-user Windows-style terminal login prompt."""
    policy = login_sim.BaselineLogin(username, password, logger=logger)
    print("+---------------------------------------+")
    print("|           WINDOWS LOGIN               |")
    print("+---------------------------------------+")

    entered_username = input("Username: ").strip()
    entered_password = getpass.getpass("Password: ")
    attempt = policy.submit(entered_username, entered_password)
    login_sim.print_login_feedback(attempt)


def run_demo(log_path: str = "login_attempts.csv") -> None:
    """Demonstrate all three policies using the same ordered guesses."""
    username = "student"
    password = "office123"
    logger = login_sim.AttemptLogger(log_path)
    simulator = login_sim.LoginSimulator(username, password, logger=logger)

    print("\nWindows Login Brute-Force Policy Comparison")
    print("-" * 90)
    print(
        f"{'Sequence':<16} {'Policy':<18} {'Processed':>10} "
        f"{'Accepted':>10} {'Reached':>8} {'Elapsed':>10}"
    )
    print("-" * 90)

    total_reaches = {
        policy: 0
        for policy in ("baseline", "fixed-window", "increasing-delay")
    }
    total_elapsed = {policy: [] for policy in total_reaches}

    for sequence_name, guesses in DEMO_SEQUENCES.items():
        results = simulator.run(guesses)

        for policy_name, attempts in results.items():
            successful_attempt = next(
                (attempt for attempt in attempts if attempt.successful),
                None,
            )
            accepted = sum(
                attempt.result != "too many attempts; try again later"
                for attempt in attempts
            )
            reached = "Yes" if successful_attempt is not None else "No"
            elapsed = (
                f"{successful_attempt.timestamp}s"
                if successful_attempt is not None
                else "N/A"
            )

            if successful_attempt is not None:
                total_reaches[policy_name] += 1
                total_elapsed[policy_name].append(successful_attempt.timestamp)

            print(
                f"{sequence_name:<16} {policy_name:<18} {len(attempts):>10} "
                f"{accepted:>10} {reached:>8} {elapsed:>10}"
            )

    print("\nUsability/security tradeoff")
    print("-" * 90)
    for policy_name in total_reaches:
        reached = total_reaches[policy_name]
        average_elapsed = (
            sum(total_elapsed[policy_name]) / len(total_elapsed[policy_name])
            if total_elapsed[policy_name]
            else None
        )
        elapsed_text = (
            f"{average_elapsed:.1f}s average"
            if average_elapsed is not None
            else "not reached"
        )
        print(
            f"{policy_name:<20} reached password in {reached}/{len(DEMO_SEQUENCES)} "
            f"sequences ({elapsed_text})"
        )

    print(
        "\nTradeoff: the baseline is fastest but offers no brute-force resistance. "
        f"The fixed-window policy reaches the password in {total_reaches['fixed-window']}"
        f"/{len(DEMO_SEQUENCES)} cases because it blocks attempts after three submissions. "
        f"Increasing delays reach it in {total_reaches['increasing-delay']}"
        f"/{len(DEMO_SEQUENCES)} cases, but add simulated waiting after failures "
        "({:.1f}s average to successful login). This slows repeated guesses while "
        "potentially inconveniencing legitimate users who mistype their password.".format(
            (
                sum(total_elapsed["increasing-delay"])
                / len(total_elapsed["increasing-delay"])
            )
            if total_elapsed["increasing-delay"]
            else 0.0
        )
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Fake Windows login and brute-force simulator")
    parser.add_argument("--demo", action="store_true", help="run the policy comparison demo")
    parser.add_argument("--username", default="student", help="configured login username")
    parser.add_argument("--password", default="office123", help="configured login password")
    parser.add_argument("--log", default="login_attempts.csv", help="attempt log CSV path")
    args = parser.parse_args()

    if args.demo:
        run_demo(args.log)
    else:
        interactive_login(args.username, args.password, login_sim.AttemptLogger(args.log))


if __name__ == "__main__":
    main()

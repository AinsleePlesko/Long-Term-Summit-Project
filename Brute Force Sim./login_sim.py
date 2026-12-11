"""Windows-style login simulator for comparing brute-force defenses.

The simulator uses a simulated clock, so delay and rate-limit behavior can be
reproduced without waiting in real time.
"""

from __future__ import annotations

import csv
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, Protocol


@dataclass
class LoginAttempt:
    """One login submission (password values are deliberately not stored)."""
    # The fields of the LoginAttempt dataclass represent the details of a login attempt,
    # including the policy used, timestamp, username, success status, result message, and any wait time in seconds.
    policy: str
    timestamp: int
    username: str
    successful: bool
    result: str
    wait_seconds: int = 0


class SimulatedClock:
    """A clock whose time advances only when requested by the simulator."""

    def __init__(self, start: int = 0) -> None:
        # Initialize the simulated clock with a starting time (default is 0 seconds).
        self.now = start

    def advance(self, seconds: int) -> None:
        # Advance the simulated clock by a specified number of seconds.
        if seconds < 0:
            raise ValueError("A simulated clock cannot move backwards")
        # Update the current time of the simulated clock by adding the specified number of seconds.
        self.now += seconds


class LoginPolicy(Protocol):
    name: str

    def submit(self, username: str, password: str) -> LoginAttempt:
        ...
        # The submit method is a protocol that defines the interface for login policies.


class AttemptLogger:
    """Append login attempts to a CSV file for later analysis."""

    # The AttemptLogger class is responsible for logging login attempts to a CSV file.
    fields = ("policy", "timestamp", "username", "successful", "result", "wait_seconds")

    def __init__(self, path: str | Path = "login_attempts.csv") -> None:
        # Initialize the AttemptLogger with a specified file path for logging attempts.
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def log(self, attempt: LoginAttempt) -> None:
        # Log a login attempt by appending it to the CSV file.
        with self.path.open("a", newline="", encoding="utf-8") as file:
            # Create a CSV DictWriter to write the login attempt data to the file.
            writer = csv.DictWriter(file, fieldnames=self.fields)
            # If the file is empty (i.e., it's a new file), write the header row before appending the attempt data.
            if file.tell() == 0:
                writer.writeheader()
            # Write the login attempt data as a row in the CSV file using the asdict function to convert the dataclass to a dictionary.
            writer.writerow(asdict(attempt))


class BaseLoginPolicy:
    def __init__(
        self,
        username: str,
        password: str,
        clock: SimulatedClock | None = None,
        logger: AttemptLogger | None = None,
    ) -> None:
        # Initialize the base login policy with the expected username, password, simulated clock, and optional logger.
        self.expected_username = username
        self.expected_password = password
        self.clock = clock or SimulatedClock()
        self.logger = logger

    def _record(self, username: str, successful: bool, result: str, wait: int = 0) -> LoginAttempt:
        # Record a login attempt by creating a LoginAttempt object and logging it if a logger is provided.
        attempt = LoginAttempt(
            policy=self.name,
            timestamp=self.clock.now,
            username=username,
            successful=successful,
            result=result,
            wait_seconds=wait,
        )
        if self.logger:
            self.logger.log(attempt)
        return attempt


class BaselineLogin(BaseLoginPolicy):
    """A login with no throttling or delay."""

    name = "baseline"

    def submit(self, username: str, password: str) -> LoginAttempt:
        # Check if the provided username and password match the expected values, and record the login attempt accordingly.
        if username == self.expected_username and password == self.expected_password:
            return self._record(username, True, "login successful")
        # If the username and password do not match, record the login attempt as unsuccessful with an appropriate message.
        return self._record(username, False, "incorrect username or password")


class FixedWindowRateLimiter(BaseLoginPolicy):
    """Allow at most max_attempts submissions in each window_seconds period."""

    # The FixedWindowRateLimiter class implements a login policy that limits the number of login attempts within a specified time window.
    name = "fixed-window"

    def __init__(
        self,
        username: str,
        password: str,
        max_attempts: int = 3,
        window_seconds: int = 10,
        clock: SimulatedClock | None = None,
        logger: AttemptLogger | None = None,
    ) -> None:
        # Initialize the FixedWindowRateLimiter with the expected username, password, maximum attempts, time window,
        # simulated clock, and optional logger.
        super().__init__(username, password, clock, logger)
        self.max_attempts = max_attempts
        self.window_seconds = window_seconds
        self.window_attempt_times: list[int] = []

    def submit(self, username: str, password: str) -> LoginAttempt:
        # Remove any attempts from the window_attempt_times list that are outside the current time window.
        cutoff = self.clock.now - self.window_seconds
        self.window_attempt_times = [time for time in self.window_attempt_times if time > cutoff]
        # If the number of attempts in the current time window exceeds the maximum allowed attempts,
        # record the login attempt as unsuccessful with a message indicating that there are too many attempts and to try again later.
        if len(self.window_attempt_times) >= self.max_attempts:
            return self._record(username, False, "too many attempts; try again later")
        # Record the current login attempt time in the window_attempt_times list.
        self.window_attempt_times.append(self.clock.now)
        # Check if the provided username and password match the expected values, and record the login attempt accordingly.
        if username == self.expected_username and password == self.expected_password:
            return self._record(username, True, "login successful")
        # If the username and password do not match, record the login attempt as unsuccessful with an appropriate message.
        return self._record(username, False, "incorrect username or password")


class IncreasingDelayPolicy(BaseLoginPolicy):
    """Advance the simulated clock by an exponential delay after failures."""

    name = "increasing-delay"

    def __init__(
        self,
        username: str,
        password: str,
        base_delay: int = 1,
        clock: SimulatedClock | None = None,
        logger: AttemptLogger | None = None,
    ) -> None:
        # Initialize the IncreasingDelayPolicy with the expected username, password, base delay for failed attempts,
        # simulated clock, and optional logger.
        super().__init__(username, password, clock, logger)
        self.base_delay = base_delay
        self.failed_attempts = 0

    def submit(self, username: str, password: str) -> LoginAttempt:
        # Calculate the wait time based on the number of failed attempts using an exponential backoff strategy.
        wait = 0 if self.failed_attempts == 0 else self.base_delay * (2 ** (self.failed_attempts - 1))
        if wait:
            self.clock.advance(wait)
        # Check if the provided username and password match the expected values, and record the login attempt accordingly.
        if username == self.expected_username and password == self.expected_password:
            self.failed_attempts = 0
            return self._record(username, True, "login successful", wait)
        # If the username and password do not match, increment the failed_attempts counter and record the login attempt
        # as unsuccessful with an appropriate message and the calculated wait time.
        self.failed_attempts += 1
        return self._record(username, False, "incorrect username or password", wait)


class LoginSimulator:
    """Run an ordered list of password guesses against multiple login policies."""

    def __init__(
        self,
        username: str,
        password: str,
        logger: AttemptLogger | None = None,
        fixed_attempt_limit: int = 3,
        fixed_window_seconds: int = 10,
        delay_seconds: int = 1,
    ) -> None:
        # Initialize the LoginSimulator with the expected username, password, optional logger, and parameters for the
        # fixed window rate limiter and increasing delay policy.
        self.username = username
        self.password = password
        self.logger = logger
        self.fixed_attempt_limit = fixed_attempt_limit
        self.fixed_window_seconds = fixed_window_seconds
        self.delay_seconds = delay_seconds

    def run(self, guesses: Iterable[str]) -> dict[str, list[LoginAttempt]]:
        """Run the same guesses, in the same order, against every policy."""
        # Create a dictionary to store the results of login attempts for each policy.
        results: dict[str, list[LoginAttempt]] = {}
        # Define a list of login policies to be tested, including the baseline login, fixed window rate limiter, and increasing delay policy.
        policies: list[LoginPolicy] = [
            BaselineLogin(self.username, self.password, logger=self.logger),
            FixedWindowRateLimiter(
                self.username,
                self.password,
                max_attempts=self.fixed_attempt_limit,
                window_seconds=self.fixed_window_seconds,
                logger=self.logger,
            ),
            IncreasingDelayPolicy(
                self.username,
                self.password,
                base_delay=self.delay_seconds,
                logger=self.logger,
            ),
        ]
        # Iterate through each policy and run the same ordered list of password guesses against it, recording the results of each login attempt.
        for policy in policies:
            ordered_results = []
            for guess in guesses:
                attempt = policy.submit(self.username, guess)
                ordered_results.append(attempt)
                if attempt.successful:
                    break
            results[policy.name] = ordered_results
        return results


def print_login_feedback(attempt: LoginAttempt) -> None:
    if attempt.successful:
        print("\nWelcome! Login successful.")
    else:
        print(f"\nLogin failed: {attempt.result}")
        
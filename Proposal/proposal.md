# Project Overview

This long-term project invites you to propose, implement, evaluate, and present your own advanced project in the field of 
computer security. In addition to requiring the completion of a significant and innovative software
tool, this project invites you to complete a series of presentations and reports. Your proposed project should clearly 
demonstrate a "security synapse" both through the connection between high-level concepts and their low-level implementation 
and technical concepts discussed in the course and their practical application to the secure use of real-world computer 
software. You may use external sources, including artificial intelligence coding assistants and online forums, during the 
completion of this project provided that you cite these sources and explain how you used them to complete the various 
components of your proposed project.

## Proposal Instructions

Provide all the requested details about your proposed security summitproject. Please note that, in addition to ensuring that 
your GitHub repositoryhas a passing build, the course instructor will also confirm that you haveadequately answered all the 
questions by providing meaningful responses toeach of them. It is important to note that if you do not provide satisfactory 
answers to all of these questions you will not earn a satisfactory assessment ofyour security synapse project proposal.

You should delete all the prompts in this file so as to ensure that the final document is a comprehensive proposal for your 
security synapse project.

## Security Summit Project Proposal

### Ainslee Plesko

### Summary Checklist

- [X] Explored various topics in the field of computer security
- [X] Provided an informative title for the proposed project
- [X] Gave a list of the overall scientific and engineering goals for the project
- [X] Wrote a proposal abstract with both an overview and the expected contributions
- [X] Outlined a design, implementation, and evaluation strategy for the project
- [X] Furnished a demonstration of project feasibility through code and/or data
- [X] Gave a list of tasks that you plan to complete after the proposal's approval
- [X] Explain how the project will help you to achieve learning outcomes
- [X] Suggested improvement for upcoming modules in the computer security course

### Potential Topics for the Security Summit Project

1. Secure key exchange for cryptography: build a key exchange system and judge security on # of attempts to break or length of time to break
2. Tracking brute force attacks: build a login simulator with defenses (rate limiting, lockout, increasing delays?) and compare num guesses or time taken with or w/o defenses in place
3. visual comparison of TCP/IP and UDP: compare packet behaviours and effects of loss/decay (how to tie this to a security question?)

#### What is the final topic that you have selected for your security summit project?

- **Chosen Topic**: Minimizing Brute-Force Attacks with Login Defenses
- **Project Overview**: I will build a self-contained, webpage-style login simulator, then compare a basic login against rate limiting and increasing delays using the same set of attempted passwords. I will measure how many guesses are accepted and how long each run takes, making the results reproducible and easy to demonstrate with code. Compared to key exchange, this does not require explaining cryptographic protocols, and compared to TCP/UDP comparison, it has a clear security question and measurable defenses.

#### What are the scientific and/or engineering goals for your chosen project?

- Build a webpage-style login simulator that tests an identical password-guess sequence against an undefended login, rate limiting, and increasing delays.
- Measure and compare the number of guesses accepted and the time each defense requires to reach the correct password.
- Evaluate how the defenses reduce brute-force effectiveness and identify their usability tradeoffs for legitimate users.

#### What is the abstract of your project proposal?

Write a one-paragraph abstract that overviews your proposed project and the expected outcomes. The content that you write here 
should be written and formatted like the abstract of a scientific paper published in an ACM or IEEE conference in the field of 
computer security. The one difference between an abstract that you read in a published research paper and this abstract is that
the one you are writing here will reference expected research results and a published paper will explain the results from a 
completed study.

This project is proposed as a reproducible security study of brute-force login defenses. A baseline authentication system is implemented and then compared against 
rate limiting, which caps failed login attempts within a time window, and progressively increasing delays, which make the user wait longer after each failed 
attempt. Each policy is tested using the same sequence of password guesses. The number of guesses processed and the time required to reach the correct password 
are measured, analyzed, and reported to demonstrate how brute-force effectiveness is reduced and how usability tradeoffs are introduced for legitimate users. 
Expected outcomes include a clear experimental methodology, a working software prototype, and a quantitative comparison that connects practical authentication 
design to core computer-security principles.


#### What are the components of your system that you are going to design and implement?

Write a one or two paragraph response to this question. Your response should highlight the names of the system components that 
you are going to build, the way in which you are going to design each specific component, and then a checklist of steps that 
you will take to actually implement and test that component. Whenever possible, please make sure that you state the specific
implementation frameworks, programming languages, and tools that you will use to design and implement each component in your 
proposed system. Make a reference to your diagram with the required file name using the Markdown-specific syntax for including an image. Please 
note that your diagram should be in the `images` sub-directory of the `writing` directory in your repository and it should be 
named `architecture.png`.


The system will contain three components: a **Login Policy Simulator**, an **Attempt-Sequence Runner**, and a **Metrics and Reporting** module. I will implement these in Python using the standard library, with no connection to real accounts or services. The simulator will run the same ordered guesses against a baseline login, a fixed-window rate limiter, and an increasing-delay policy. A simulated clock will make delay behavior reproducible without requiring real waits. The runner will pass the sequence to each policy, and the reporting module will summarize attempts processed, simulated elapsed time, and whether the correct password was reached. Because the login simulator will be designed similar to that of a webpage, I need to implement web reliability and automation software. The component flow is shown in the architecture diagram: ![Architecture diagram: attempt sequence flows into the login policy simulator, whose results flow into metrics and reporting](images/architecture.png).

The implementation and testing checklist is:
- [ ] Define a shared policy interface and implement baseline, fixed-window rate-limit, and increasing-delay policies.
- [ ] Create a deterministic runner that supplies the same guesses and simulated timestamps to every policy.
- [ ] Record outcomes and produce a command-line comparison table of attempts and simulated time.
- [ ] Add Python `unittest` tests for successful and failed logins, rate-limit windows, increasing delays, and repeatable results.
- [ ] Run a sample sequence across all policies, verify results against expected values, and document limitations, including that the simulator does not model network or distributed-system effects.

#### What is some convincing evidence of feasibility for your proposed project?

Along with furnishing two fenced code blocks, write a one or two paragraph response to this question. Your response to 
this question should contain at least two fenced code blocks. The first fenced code block should contain a code snippet that 
demonstrates the feasibility of your proposed project. The second fenced code block should contain the output from running the 
code snippet. The code segment that you furnish should make it clear that it is possible for you to complete the proposed 
project during the remainder of the academic semester. After you have finished both of the code blocks, please write one or
two paragraphs that explain how the code snippet demonstrates project feasibility.

```python
"""code feasibility portion."""
    # all portions grabbed either from the course slides or google AI overview, and will need reviwed/editted
    # all parts will also need implemented together more cohesively than they are currently - this is just a draft


# sample brute force - ceasar specific
# ----------------------------------------
message = 'guv6Jv6Jz!J6rp5r7Jzr66ntrM'
SYMBOLS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz1234567890 !?.'
for key in range(len(SYMBOLS)):
    translated = ''
    for symbol in message:
        if symbol in SYMBOLS:
            symbolIndex = SYMBOLS.find(symbol)
            translatedIndex = symbolIndex - key
            # Handle the wraparound:
            if translatedIndex < 0:
                translatedIndex = translatedIndex + len(SYMBOLS)
            # Append the decrypted symbol:
            translated = translated + SYMBOLS[translatedIndex]
        else:
            # Append the symbol without encrypting/decrypting:
            translated = translated + symbol
    # Display every possible decryption:
    print('Key #%s: %s' % (key, translated))


# sample login
# -------------------------------
import tkinter as tk
from tkinter import messagebox

def handle_login():
    if user_entry.get() == "admin" and pass_entry.get() == "password123":
        messagebox.showinfo("Success", "Welcome back!")
        root.destroy()
    else:
        messagebox.showerror("Error", "Invalid credentials")

# Window setup
root = tk.Tk()
root.title("Login Screen")
root.geometry("250x150")

# Elements
tk.Label(root, text="Username").pack(pady=5)
user_entry = tk.Entry(root)
user_entry.pack()

tk.Label(root, text="Password").pack(pady=5)
pass_entry = tk.Entry(root, show="*")
pass_entry.pack()

tk.Button(root, text="Login", command=handle_login).pack(pady=10)

root.mainloop()


# sample fixed-window rate limiter
# -------------------------------
import time

class FixedWindowRateLimiter:

    def __init__(self, max_requests: int, window_size_in_seconds: int):
        self.max_requests = max_requests
        self.window_size = window_size_in_seconds
        # Tracks user_id -> (window_start_time, request_count)
        self.windows = {}

    def is_allowed(self, user_id: str) -> bool:
        current_time = time.time()
        # Calculate the current window's starting boundary
        current_window_start = int(current_time / self.window_size) * self.window_size

        if user_id not in self.windows:
            # First request from this user
            self.windows[user_id] = [current_window_start, 1]
            return True

        window_start, count = self.windows[user_id]

        if current_window_start > window_start:
            # The previous window expired. Reset for the new window.
            self.windows[user_id] = [current_window_start, 1]
            return True
        else:
            # We are within the same window. Check the limit.
            if count < self.max_requests:
                self.windows[user_id][1] += 1
                return True
            else:
                # Rate limit exceeded
                return False


    # --- Example Usage ---
    if __name__ == "__main__":
        # Allow a maximum of 3 requests every 5 seconds
        limiter = FixedWindowRateLimiter(max_requests=3, window_size_in_seconds=5)
        user = "user_1"

        print("--- Testing rapid burst of requests ---")
        for i in range(1, 6):
            allowed = limiter.is_allowed(user)
            print(f"Request {i}: {'Allowed' if allowed else 'Blocked'}")

        print("\n--- Waiting 5 seconds for the window to reset ---")
        time.sleep(5)

        print("\n--- Testing after window reset ---")
        allowed = limiter.is_allowed(user)
        print(f"Request 6: {'Allowed' if allowed else 'Blocked'}")

# sample increasing delay policy
# -------------------------------
import random
import time


class IncreasingDelayPolicy:

    def __init__(
        self,
        base_delay: float = 1.0,
        max_delay: float = 32.0,
        factor: float = 2.0,
        jitter: bool = True,
    ):
        self.base_delay = base_delay  # Initial delay in seconds
        self.max_delay = max_delay  # Caps the maximum wait time
        self.factor = factor  # Multiplier for each subsequent failure
        self.jitter = jitter  # Adds randomness to prevent synchronization

    def calculate_delay(self, attempt: int) -> float:
        """Calculates the delay for a given attempt number (0-indexed)."""
        # Calculate exponential delay: base_delay * (factor ^ attempt)
        delay = self.base_delay * (self.factor**attempt)

        # Cap the delay to the maximum allowed limit
        delay = min(delay, self.max_delay)

        if self.jitter:
            # Full jitter: picks a random value between 0 and the current delay
            delay = random.uniform(0, delay)

        return delay

    def execute_with_retry(self, operation_func, max_attempts: int = 5):
        """Executes a function, retrying with increasing delays if it fails."""
        for attempt in range(max_attempts):
            try:
                # Try executing the passed function
                return operation_func()
            except Exception as e:
                print(f"[Attempt {attempt + 1}/{max_attempts}] Failed: {e}")

                if attempt == max_attempts - 1:
                    # Don't sleep if it's the last attempt
                    raise e

                # Calculate wait time and sleep
                wait_time = self.calculate_delay(attempt)
                print(f"Waiting {wait_time:.2f} seconds before retrying...")
                time.sleep(wait_time)


# --- Example Usage ---
if __name__ == "__main__":
    # Simulate a flaky external API call
    call_count = 0

    def unreliable_api_call():
        global call_count
        call_count += 1
        if call_count < 4:
            raise ConnectionError("Server is temporarily unavailable.")
        return "Success! Data retrieved."

    # Initialize policy: Start at 1s, double each time, max out at 10s
    policy = IncreasingDelayPolicy(base_delay=1.0, max_delay=10.0, factor=2.0)

    print("--- Starting Operation with Increasing Delay ---")
    try:
        result = policy.execute_with_retry(unreliable_api_call, max_attempts=5)
        print(f"\nResult: {result}")
    except Exception:
        print("\nOperation failed permanently after all retries.")

# sample progresively increasing delays
# -------------------------------
import time


class ProgressiveDelayPolicy:

    def __init__(self, step_increment: float = 2.0, max_delay: float = 15.0):
        self.step_increment = step_increment  # Time added per consecutive failure
        self.max_delay = max_delay  # Cap on the maximum delay

    def get_delay(self, failure_count: int) -> float:
        """Calculates a linear progressive delay based on failure count."""
        if failure_count <= 0:
            return 0.0

        # Linear progression: 2s, 4s, 6s, 8s...
        calculated_delay = failure_count * self.step_increment

        # Cap the penalty delay
        return min(calculated_delay, self.max_delay)


# --- Example Usage: Mock Login System ---
if __name__ == "__main__":
    policy = ProgressiveDelayPolicy(step_increment=2.0, max_delay=8.0)

    # Dictionary to keep track of consecutive failures per user
    user_failures = {}

    def attempt_login(username, password):
        global user_failures

        # Initialize user tracking if not present
        if username not in user_failures:
            user_failures[username] = 0

        failures = user_failures[username]

        # 1. Enforce the progressive penalty delay BEFORE processing
        if failures > 0:
            delay = policy.get_delay(failures)
            print(
                f"[SECURITY] User '{username}' restricted. Enforcing progressive delay of {delay}s..."
            )
            time.sleep(delay)

        # 2. Simulate authentication check
        if password == "correct_password":
            print(f"Login Successful for '{username}'!")
            user_failures[username] = 0  # Reset on success
            return True
        else:
            user_failures[username] += 1
            print(
                f"Login Failed for '{username}'. Total consecutive failures: {user_failures[username]}"
            )
            return False


    # Simulate a user guessing a password repeatedly
    print("--- Simulating Repeated Login Failures ---")
    attempt_login("admin", "wrong_1")  # 0 failures prior: No delay. Sets failures to 1.
    attempt_login("admin", "wrong_2")  # 1 failure prior: Delays 2s. Sets failures to 2.
    attempt_login("admin", "wrong_3")  # 2 failures prior: Delays 4s. Sets failures to 3.
    attempt_login("admin", "wrong_4")  # 3 failures prior: Delays 6s. Sets failures to 4.
    attempt_login("admin", "wrong_5")  # 4 failures prior: Delays 8s (Capped). Sets failures to 5.

    print("\n--- Simulating a Correct Password Attempt ---")
    attempt_login("admin", "correct_password")  # 5 failures prior: Delays 8s (Capped). Resets counter.
```

```txt
# code output - all sample given the above code will need reviewed before implementation is final


# sample brute force - ceasar specific
# -------------------------------
Key #0: guv6Jv6Jz!J6rp5r7Jzr66ntrM
Key #1: ftu5Iu5Iy I5qo4q6Iyq55msqL
Key #2: est4Ht4Hx0H4pn3p5Hxp44lrpK
Key #3: drs3Gs3Gw9G3om2o4Gwo33kqoJ
Key #4: cqr2Fr2Fv8F2nl1n3Fvn22jpnI
Key #5: bpq1Eq1Eu7E1mkzm2Eum11iomH
Key #6: aopzDpzDt6Dzljyl1DtlzzhnlG
Key #7: ZnoyCoyCs5CykixkzCskyygmkF
Key #8: YmnxBnxBr4BxjhwjyBrjxxfljE
Key #9: XlmwAmwAq3AwigvixAqiwwekiD
Key #10: Wklv.lv.p2.vhfuhw.phvvdjhC
Key #11: Vjku?ku?o1?ugetgv?oguucigB
Key #12: Uijt!jt!nz!tfdsfu!nfttbhfA
Key #13: This is my secret message.
Key #14: Sghr0hr0lx0rdbqds0ldrrZfd?
Key #15: Rfgq9gq9kw9qcapcr9kcqqYec!
Key #16: Qefp8fp8jv8pbZobq8jbppXdb 
Key #17: Pdeo7eo7iu7oaYnap7iaooWca0
Key #18: Ocdn6dn6ht6nZXmZo6hZnnVbZ9
Key #19: Nbcm5cm5gs5mYWlYn5gYmmUaY8
Key #20: Mabl4bl4fr4lXVkXm4fXllTZX7
Key #21: LZak3ak3eq3kWUjWl3eWkkSYW6
Key #22: KYZj2Zj2dp2jVTiVk2dVjjRXV5
Key #23: JXYi1Yi1co1iUShUj1cUiiQWU4
Key #24: IWXhzXhzbnzhTRgTizbThhPVT3
Key #25: HVWgyWgyamygSQfShyaSggOUS2
Key #26: GUVfxVfxZlxfRPeRgxZRffNTR1
Key #27: FTUewUewYkweQOdQfwYQeeMSQz
Key #28: ESTdvTdvXjvdPNcPevXPddLRPy
Key #29: DRScuScuWiucOMbOduWOccKQOx
Key #30: CQRbtRbtVhtbNLaNctVNbbJPNw
Key #31: BPQasQasUgsaMKZMbsUMaaIOMv
Key #32: AOPZrPZrTfrZLJYLarTLZZHNLu
Key #33: .NOYqOYqSeqYKIXKZqSKYYGMKt
Key #34: ?MNXpNXpRdpXJHWJYpRJXXFLJs
Key #35: !LMWoMWoQcoWIGVIXoQIWWEKIr
Key #36:  KLVnLVnPbnVHFUHWnPHVVDJHq
Key #37: 0JKUmKUmOamUGETGVmOGUUCIGp
Key #38: 9IJTlJTlNZlTFDSFUlNFTTBHFo
Key #39: 8HISkISkMYkSECRETkMESSAGEn
Key #40: 7GHRjHRjLXjRDBQDSjLDRR.FDm
Key #41: 6FGQiGQiKWiQCAPCRiKCQQ?ECl
Key #42: 5EFPhFPhJVhPB.OBQhJBPP!DBk
Key #43: 4DEOgEOgIUgOA?NAPgIAOO CAj
Key #44: 3CDNfDNfHTfN.!M.OfH.NN0B.i
Key #45: 2BCMeCMeGSeM? L?NeG?MM9A?h
Key #46: 1ABLdBLdFRdL!0K!MdF!LL8.!g
Key #47: z.AKcAKcEQcK 9J LcE KK7? f
Key #48: y?.Jb.JbDPbJ08I0KbD0JJ6!0e
Key #49: x!?Ia?IaCOaI97H9JaC9II5 9d
Key #50: w !HZ!HZBNZH86G8IZB8HH408c
Key #51: v0 GY GYAMYG75F7HYA7GG397b
Key #52: u90FX0FX.LXF64E6GX.6FF286a
Key #53: t89EW9EW?KWE53D5FW?5EE175Z
Key #54: s78DV8DV!JVD42C4EV!4DDz64Y
Key #55: r67CU7CU IUC31B3DU 3CCy53X
Key #56: q56BT6BT0HTB2zA2CT02BBx42W
Key #57: p45AS5AS9GSA1y.1BS91AAw31V
Key #58: o34.R4.R8FR.zx?zAR8z..v2zU
Key #59: n23?Q3?Q7EQ?yw!y.Q7y??u1yT
Key #60: m12!P2!P6DP!xv x?P6x!!tzxS
Key #61: lz1 O1 O5CO wu0w!O5w  sywR
Key #62: kyz0Nz0N4BN0vt9v N4v00rxvQ
Key #63: jxy9My9M3AM9us8u0M3u99qwuP
Key #64: iwx8Lx8L2.L8tr7t9L2t88pvtO
Key #65: hvw7Kw7K1?K7sq6s8K1s77ousN

# sample login
# -------------------------------
- opens a small GUI window titled Login Screen; does not print output in the terminal
- the window has a username and password field, where the passwork is masked, an da Login button
- entering the correct info shows "Success" and "Welcom eback!" before closing the window
- entering incorrect info shows "Error" and "Invalid Credentials"; login window remains open


# sample fixed-window rate limiter
# -------------------------------
--- Testing rapid burst of requests ---
Request 1: Allowed
Request 2: Allowed
Request 3: Allowed
Request 4: Blocked
Request 5: Blocked

--- Waiting 5 seconds for the window to reset ---

--- Testing after window reset ---
Request 6: Allowed


# sample increasing delay policy
# -------------------------------
--- Starting Operation with Increasing Delay ---
[Attempt 1/5] Failed: Server is temporarily unavailable.
Waiting 0.64 seconds before retrying...
[Attempt 2/5] Failed: Server is temporarily unavailable.
Waiting 1.41 seconds before retrying...
[Attempt 3/5] Failed: Server is temporarily unavailable.
Waiting 3.11 seconds before retrying...

Result: Success! Data retrieved.


# sample progresively increasing delays
# -------------------------------
--- Simulating Repeated Login Failures ---
Login Failed for 'admin'. Total consecutive failures: 1
[SECURITY] User 'admin' restricted. Enforcing progressive delay of 2.0s...
Login Failed for 'admin'. Total consecutive failures: 2
[SECURITY] User 'admin' restricted. Enforcing progressive delay of 4.0s...
Login Failed for 'admin'. Total consecutive failures: 3
[SECURITY] User 'admin' restricted. Enforcing progressive delay of 6.0s...
Login Failed for 'admin'. Total consecutive failures: 4
[SECURITY] User 'admin' restricted. Enforcing progressive delay of 8.0s...
Login Failed for 'admin'. Total consecutive failures: 5

--- Simulating a Correct Password Attempt ---
[SECURITY] User 'admin' restricted. Enforcing progressive delay of 8.0s...
Login Successful for 'admin'!

```

The code snippets demonstrates project feasibility because it shows the core simulation logic for the proposed system: a sequence of guessed passwords is processed under different login policies, and the output clearly illustrates how repeated failures trigger security controls such as rate limiting and progressive delays while a correct password still succeeds. This is a strong proof of concept because it validates that the project can be implemented as a Python-based simulator with deterministic inputs, observable security behavior, and measurable outcomes, all without requiring a full production environment. I will continue to refine this example as the project evolves to ensure that the implementation remains accurate, scalable, and aligned with the final goals and evaluation criteria of the proposal.

#### What tasks will you complete after the approval of your project proposal?

Write a list of at least five tasks that you will complete after the approval of your project proposal. The steps that 
you furnish should be in the order that you will complete them and include technical details about what you
will build and how you will evaluate your progress on each task.

1. Design the simulator architecture and define the common login-policy interface, including a baseline policy, a fixed-window rate-limit policy, and an increasing-delay policy. I will implement each policy as a Python class and confirm that they all accept the same input sequence of guessed passwords and timestamps.
2. Build the deterministic attempt runner and simulated clock so that the same password sequence is tested against every policy under identical conditions. I will evaluate progress by verifying that each run produces the same guessed order, the same number of failed attempts before success, and repeatable timing values.
3. Implement the metrics and reporting module to record accepted guesses, rejected attempts, elapsed simulated time, and the final outcome for each policy. I will test the reporting output by comparing the generated command-line results against expected values for a small sample dataset.
4. Create a Python `unittest` suite covering success cases, repeated wrong guesses, rate-limit lockouts, increasing delays, and edge conditions such as the correct password appearing after many failed attempts. I will consider the task complete when all tests pass and when the suite demonstrates that the policies behave as intended under controlled inputs.
5. Run a comparative evaluation across several password-guess sequences and summarize the results in a table and short narrative explaining the tradeoff between security and usability. I will assess the project’s success by showing that the defended systems block or slow brute-force attempts while still permitting legitimate users to authenticate with minimal delay, and I will document any limitations of the simulator.

### Learning Objectives

After consulting the [Learning Objectives](https://securitysynapse.org/syllabus/#learning-objectives) for the
Computer Security course, pick at least two or three of them that **connect to your proposed computer security project** and 
write the learning objective in its entirety below this paragraph. Next, accurately assess your current attainment of that 
learning objective on a scale between 1 and 5 where 1 indicates that you are emerging as a learner for the objective and 5 
indicates that you are computer security engineer who expertly completes tasks associated with the learning objective and are 
prepared to effectively teach it to others.

### Restatement of Learning Objectives

1. **CS-403**-01: Correctly identify the threats to an application’s security and describe the suitable mitigation(s) for addressing the threats.
2. **CS-403**-04: Evaluate the effectiveness of various hardware and software systems with respect to computer security.

### Assessment of Your Current Level of Attainment of the Learning Objectives

1. 4 - proficient
2. 3 - competent

#### Assessing Current Level of Attainment for First Learning Objective

- [ ] 1 (**Emerging**): The security engineer is beginning to learn this skill or concept and needs significant guidance and/or support.
- [ ] 2 (**Developing**): The security engineer has some understanding but still needs help and practice to fully grasp the skill or concept.
- [ ] 3 (**Competent**): The security engineer has a solid understanding and can independently apply the skill or concept most of the time.
- [X] 4 (**Proficient**): The security engineer has a deep understanding and can consistently apply the skill or concept independently and effectively.
- [ ] 5 (**Expert**): The security engineer has mastered the skill or concept and can apply it in complex situations and even teach it to others.

#### Assessing Current Level of Attainment for Second Learning Objective

- [ ] 1 (**Emerging**): The security engineer is beginning to learn this skill or concept and needs significant guidance and/or support.
- [ ] 2 (**Developing**): The security engineer has some understanding but still needs help and practice to fully grasp the skill or concept.
- [X] 3 (**Competent**): The security engineer has a solid understanding and can independently apply the skill or concept most of the time.
- [ ] 4 (**Proficient**): The security engineer has a deep understanding and can consistently apply the skill or concept independently and effectively.
- [ ] 5 (**Expert**): The security engineer has mastered the skill or concept and can apply it in complex situations and even teach it to others.

## Course Assessment

As you complete your project's proposal, please reflect on your experiences to date in the computer security course and answer 
the following questions. Please note that your responses to these questions will neither positively nor negatively influence 
your grade in the computer security course. With that said, you should honestly answer these questions so that the course
instructor can best ensure that they delivered appropriate instruction during the remainder of the semester. Finally, please 
note that the responses that you give in this subsection should apply to your experiences during the class and laboratory 
sessions and during the completion of the prior computer security projects.

### On a scale from 1 to 5, please respond to this assertion from your perspective: "I was challenged intellectually by the content and activities during this module"

Please create a filled checkbox for the level that best describes your perspective

- [ ] 1: Strongly Disagree
- [ ] 2: Disagree
- [ ] 3: Neutral
- [ ] 4: Agree
- [X] 5: Strongly Agree

### On a scale from 1 to 5, please respond to this assertion from your perspective: "I had plenty of support from my professor, my classmates, and the course software as I worked during this module"

Please create a filled checkbox for the level that best describes your perspective

- [ ] 1: Strongly Disagree
- [ ] 2: Disagree
- [ ] 3: Neutral
- [ ] 4: Agree
- [X] 5: Strongly Agree

### On a scale from 1 to 5, please respond to this assertion from your perspective: "I am closer to mastering the technical and scientific concepts of the course now than I was at the start of this semester."

Please create a filled checkbox for the level that best describes your perspective

- [ ] 1: Strongly Disagree
- [ ] 2: Disagree
- [ ] 3: Neutral
- [X] 4: Agree
- [ ] 5: Strongly Agree

### On a scale from 1 to 5, please respond to this assertion from your perspective: "I felt that I was a part of a community of computer security engineers during the past module."

Please create a filled checkbox for the level that best describes your perspective

- [ ] 1: Strongly Disagree
- [ ] 2: Disagree
- [ ] 3: Neutral
- [X] 4: Agree
- [ ] 5: Strongly Agree

### On a scale from 1 to 5, please respond to this assertion from your perspective: "During the past module I made progress in mastering the technical knowledge and skills in computer security because of my own efforts and choices."

Please create a filled checkbox for the level that best describes your perspective

- [ ] 1: Strongly Disagree
- [ ] 2: Disagree
- [] 3: Neutral
- [X] 4: Agree
- [ ] 5: Strongly Agree

### Write three sentences that summarize your overall experience in the computer security course for this module. What do you think that we should keep doing? What do you think that we should stop doing? What suggestion can you offer for a task that we can start doing to improve the next module of the course?

#### Sentence One: Answer the question `What do you think that we should keep doing? Why?`

I think that we should keep doing a mix of in-person skill checks and programming skill checks because it gives us two different formats in which to test our understanding.

#### Sentence Two: Answer the question `What do you think that we should stop doing? Why?`

I think that we should stop doing nothing because I haven't found anything we should stop.

#### Sentence Three: Answer the question `What do you think that we should start doing? Why`

I think that we should start doing a pitch a question/answer session similar to those we've done in CMPSC204 because it opens the floor for students to deicde if additional time is needed on a topic(s), or if we can move on as expected.

## References
- potential sample tools to use? --> https://pentest-tools.com/vs/hydra
- I'm doing a simple brute force attack, but future work could include other types --> https://www.imperva.com/learn/application-security/brute-force-attack/
- Course Slides (Brute Force Ceasar Cipher code)
- Google AI Overview (feasibility of project code proof)
- VS Code Github CoPilot Extension (clean up some formatting throughout the file)

## Pontential Future Sources to Look Into
- Selenium --> https://www.selenium.dev/
- Playwright --> https://playwright.dev/
- Jenga --> https://pypi.org/project/jenga/
- Flask --> https://flask.palletsprojects.com/en/stable/
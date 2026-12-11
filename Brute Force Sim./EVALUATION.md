# Simulator Evaluation

## Comparative results

The demo runs three ordered guess sequences against the baseline, fixed-window,
and increasing-delay policies. The table below reports the deterministic results
from `python full_sim.py --demo`.

| Sequence | Policy | Processed | Not blocked | Password reached | Simulated elapsed |
|---|---|---:|---:|---|---:|
| Early success | Baseline | 1 | 1 | Yes | 0 s |
| Early success | Fixed window | 1 | 1 | Yes | 0 s |
| Early success | Increasing delay | 1 | 1 | Yes | 0 s |
| Late success | Baseline | 5 | 5 | Yes | 0 s |
| Late success | Fixed window | 5 | 3 | No | N/A |
| Late success | Increasing delay | 5 | 5 | Yes | 15 s |
| No success | Baseline | 5 | 5 | No | N/A |
| No success | Fixed window | 5 | 3 | No | N/A |
| No success | Increasing delay | 5 | 5 | No | N/A |

“Not blocked” counts submissions admitted by the policy; it does not mean the
credentials were correct. Blocked submissions are still processed and recorded.
The fixed-window policy allows three submissions in this run's window and blocks
the rest.

Across these cases, the baseline and increasing-delay policies reach the correct
password in two of three sequences. The fixed-window policy reaches it in one of
three. Successful baseline logins take 0 simulated seconds on average; successful
increasing-delay logins average 7.5 seconds (0 seconds for early success and
15 seconds for late success).

## Security and usability tradeoffs

- **Baseline:** Lowest friction and immediate successful logins, but repeated
  guesses are not throttled.
- **Fixed window:** Strongly limits repeated submissions, but can block a
  legitimate user who enters the correct password only after three mistakes.
- **Increasing delay:** Slows repeated guesses while still allowing a later
  correct password. Its exponential waits can make recovery inconvenient after
  several mistakes.

These are controlled, in-memory simulations using one account and a simulated
clock. They do not model network latency, concurrent clients, distributed
servers, or real authentication storage.

## Edge-case checks

Run the unit tests with `python -m unittest -v`. The suite checks correct and
incorrect credentials, the fixed-window limit and exact expiration boundary,
exponential delay progression, success after repeated failures, and deterministic
results. It also checks that empty guess lists yield empty policy results without
creating attempt rows, that repeated CSV logging appends rows under one header
without recording passwords, and that demo counts and elapsed times match both
the simulated attempts and CSV records.

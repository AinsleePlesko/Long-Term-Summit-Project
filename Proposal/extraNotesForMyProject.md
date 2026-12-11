"""Extra notes from class discussions surrounding my project."""

## Initial Project Assignment (10/16):
## ------------------------------------
1. Secure key Exchange:
    - build a small demo that performs a key exchange and shows whether two parties get the same result
    - test normal and tampered exchanges
    - use preexisting crypto libraries?
    - am I testing "more secure" or something else, and how do I actually test this? (# of attempts before
    breaking, length of time, etc.)

2. Brute Force Attacks:
    - build a login simulator with defenses (rate limiting, lockout, increasing delays?)
    - compares num guesses or time taken with or w/o defenses in place

3. TCP/IP vs UDP:
    - compare packet behaviours and effects of loss/decay
    - kinda feels just network display rn and not a security tool (how to tie this to a security question?)


## Project Check-In #1 (10/23):
## -----------------------------
1. my project is webpage login focused, so look into web reliability and automation services
    - Selenium or PlayWright (webpage automation)
    - Jenga or Flask for the login feature (web functionality & reliability)
2. Focus on the defences and safety rather than the attack itself
    - may ruin the validity of this study because of bias
    - find some brute force attack setup in a given library and build the software around that
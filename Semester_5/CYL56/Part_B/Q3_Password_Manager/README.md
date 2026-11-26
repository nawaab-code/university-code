# Part B, Question 3: Secure Password Manager with Hashing and Strength Checking

## Question

Develop a Python program that generates a cryptographically secure random password, evaluates it against strength criteria, hashes it with a random salt using SHA-256, and verifies both a correct and an incorrect password against the stored hash.

## Brief Explanation

Generates a secure random password, reports all five strength checks, salts and hashes it, and verifies two guesses.

## Extensive Explanation

- `secrets.choice` generates 14 characters and repeats until all strength checks pass.
- Checks: length >= 8, uppercase, lowercase, digit, and a character from !@#$%.
- A fresh token_hex(16) salt is prepended to the password before SHA-256. Verification uses hmac.compare_digest.
- Output includes five PASS labels, score 5/5, a salt preview, correct=True, and wrong=False.
- Passwords are printed for the exercise only. SHA-256 is required by the lab; actual password storage needs a password hashing scheme such as scrypt or PBKDF2.

## How to Operate/Run the Files

From this question folder:

```sh
python3 main.py
```

Run twice: password and salt change, while the five checks pass and verification returns True then False.

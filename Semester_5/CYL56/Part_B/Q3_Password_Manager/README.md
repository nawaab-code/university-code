# Part B, Question 3: Secure Password Manager with Hashing and Strength Checking

## Question

Develop a Python program that generates a cryptographically secure random password, evaluates it against strength criteria, hashes it with a random salt using SHA-256, and verifies both a correct and an incorrect password against the stored hash.

## Brief Explanation

Generates a random password, prints five strength checks, hashes it with a random salt, and verifies two guesses.

## How it works

- `generate` picks one character from each required group, fills the remaining positions, and shuffles. It always produces all four character types without retrying.
- `strength` checks length >= 8, uppercase, lowercase, digits, and !@#$%. The default generated length is 14.
- `digest` hashes salt + password using SHA-256; hmac.compare_digest checks guesses against the stored digest.
- Printing the password and using SHA-256 follow the classroom exercise. Real password storage needs a dedicated password hashing algorithm.

## Run

From this question folder:

```sh
python3 main.py
```

Expected: five PASS results, score 5/5, correct password True, wrong password False. Random values change each run.

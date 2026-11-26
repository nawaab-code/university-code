# Part A, Question 1: Input Validation using Regular Expressions

## Question

Implement a C++ program to validate user inputs using regular expressions. Validate an email address against a standard pattern and an age value within the range 1–120. Test both valid and invalid inputs for each field and display appropriate YES/NO results.

## Brief Explanation

Validates interactive email and age input; prints YES/NO for each.

## Extensive Explanation

- The email regex rejects consecutive dots and leading/trailing dots in the local part.
- Domain labels cannot start or end with a hyphen. The domain needs a dot and an alphabetic suffix of at least two letters.
- Age must contain one to three digits and be from 1 to 120. Input is checked before conversion.
- This is a classroom syntax check, not a complete email standard parser or mailbox lookup.

## How to Operate/Run the Files

From this question folder:

```sh
g++ -std=c++17 -Wall -Wextra -pedantic main.cpp -o main
./main
```

Enter `user@example.com` and `25`: both YES. Run again with `user..name@example.com` and `121`: both NO.

# Part A, Question 3: Safe Arithmetic and Integer Overflow Detection

## Question

Implement a C++ program that implements safe addition and multiplication operations which detect integer overflow before performing the calculation. Throw an appropriate exception if overflow would occur. Demonstrate correct results for normal inputs and exception handling for overflow cases.

## Brief Explanation

A menu accepts two integers and performs checked addition, subtraction, multiplication, or division.

## Extensive Explanation

- Choose 1 Add, 2 Subtract, 3 Multiply, 4 Divide, or 0 Exit.
- Addition/subtraction compare operands against int bounds before calculating. Multiplication uses sign-specific division checks.
- Division rejects zero and INT_MIN / -1. Subtraction avoids negating INT_MIN.
- Arithmetic exceptions print a rejection and return to the menu; malformed or out-of-range integer input ends the program with an error.

## How to Operate/Run the Files

From this question folder:

```sh
g++ -std=c++17 -Wall -Wextra -pedantic main.cpp -o main
./main
```

Try `1`, `10 20` (30), then `3`, `5 6` (30). On a 32-bit int platform try `1`, `2147483647 1` (overflow), and `4`, `5 0` (division by zero). Enter `0` to exit.

# Part A, Question 2: Buffer Overflow Prevention using Encapsulation

## Question

Implement a C++ class that encapsulates a fixed-size character buffer and prevents buffer overflow by checking input length before writing. Throw an appropriate exception if the input exceeds buffer capacity. Demonstrate both safe storage and overflow detection.

## Brief Explanation

Encapsulates a 64-byte buffer, checks capacity, and provides size() and clear().

## Extensive Explanation

- The maximum input is 63 bytes; the last byte is reserved for the NUL terminator.
- `store` checks before copying and throws `std::overflow_error` without changing the old value.
- `size()` returns the stored byte count; `clear()` uses `memset` and resets the count.
- The demo stores `Hello, Secure World!`, prints size 20, clears it, then rejects 100 bytes. Ordinary memset demonstrates clearing; it is not a guaranteed cryptographic memory wipe.

## How to Operate/Run the Files

From this question folder:

```sh
g++ -std=c++17 -Wall -Wextra -pedantic main.cpp -o main
./main
```

Expected: stored greeting, size 20, size after clear 0, and a caught overflow exception.

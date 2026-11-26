# Part A, Question 5: Memory Safety using RAII and Smart Pointers

## Question

Design a C++ class that manages a dynamically allocated integer array using RAII and smart pointers. Implement bounds-checked access that throws an exception for invalid indices and demonstrate that memory is released automatically when the object goes out of scope, without any explicit delete.

## Brief Explanation

Owns an integer array with unique_ptr, checks access, and adds display(), sum(), and clear().

## Extensive Explanation

- `at(i)` rejects i >= size before reading or writing.
- The five-element example prints `0 10 20 30 40` and sum 100, then catches an invalid index.
- Leaving the inner scope destroys the unique_ptr and frees its array without delete.
- `clear()` calls reset() and sets size to zero. A second array demonstrates sum 0 and rejected access after clearing.
- `sum()` uses long long to avoid ordinary int-sum overflow for this small demo.

## How to Operate/Run the Files

From this question folder:

```sh
g++ -std=c++17 -Wall -Wextra -pedantic main.cpp -o main
./main
```

Expected: five values, sum 100, a caught bounds error, a scope-exit message, and safe behavior after clear().

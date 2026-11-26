# Part A, Question 6: Exception-Safe Secure Logging

## Question

Build a C++ logging class that writes timestamped, severity-labelled entries to a file in append mode. The class must fail immediately if the log file cannot be opened, reject empty messages with an exception, and release the file handle automatically on destruction. Demonstrate logging at multiple severity levels and empty-message rejection.

## Brief Explanation

Appends timestamped entries, prints them to the console, and rejects blank messages.

## Extensive Explanation

- The ofstream constructor is checked, and its destructor closes the file automatically.
- Entries use DD-MM-YYYY HH:MM:SS and INFO/WARNING/ERROR labels.
- Empty messages and messages containing only spaces, tabs, or line breaks throw invalid_argument.
- Each write is flushed and checked. The demo writes three entries and catches two blank-message attempts.

## How to Operate/Run the Files

From this question folder:

```sh
g++ -std=c++17 -Wall -Wextra -pedantic main.cpp -o main
./main
```

Each run appends three entries to `app.log`. Run `cat app.log` to inspect them.

# Part A, Question 4: Secure File Handling with Path Traversal Prevention

## Question

Implement a C++ file handling module that validates file paths before performing any read or write operation. Reject paths containing directory traversal sequences or sensitive system directories. Demonstrate successful file operations on a safe path and rejection of a malicious traversal path.

## Brief Explanation

Allows only relative .txt names beneath /tmp/secure, validating before each file open.

## Extensive Explanation

- The demo creates `/tmp/secure` and writes/reads `note.txt` inside it.
- Rejects absolute paths, `.`/`..` components, `~`, other extensions, and symlinks along the path.
- Demonstrates traversal, system path, tilde, and extension rejection.
- Keep the directory writable only by trusted users: this classroom check has a check/open race and is not a replacement for descriptor-based filesystem security.

## How to Operate/Run the Files

From this question folder:

```sh
g++ -std=c++17 -Wall -Wextra -pedantic main.cpp -o main
./main
```

Expected: `Read: Safe content` and four rejection messages. The demo writes `/tmp/secure/note.txt`.

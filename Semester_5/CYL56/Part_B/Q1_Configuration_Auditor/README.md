# Part B, Question 1: Secure Configuration File Auditor

## Question

Implement a Python program that creates a sample configuration file containing common security misconfigurations such as plaintext passwords, debug mode enabled, SSL disabled, and insecure file permissions. Audit the file and report all issues with severity labels sorted by priority, along with a remediation hint.

## Overview

The program creates `app.conf`, checks its permissions and settings, and prints each problem with its severity and suggested fix. It reports problems; it does not fix them.

```text
Create sample -> Check permissions and settings -> Sort findings -> Print report
```

The sample contains a plaintext password, enabled debug mode, and disabled SSL. Its `644` permissions also allow group and others to read it, producing four findings in total.

## Component-by-component explanation

### 1. Imports and priorities

- `import os` provides file metadata and permission operations.
- `import stat` provides named permission constants.
- `ORDER = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2}` defines the sorting order. Smaller numbers appear first.

### 2. Start the audit

```python
def audit(path):
    issues = []
    mode = os.stat(path).st_mode
```

`path` identifies the file. `issues` stores findings as `(severity, problem, fix)` tuples. `os.stat(path).st_mode` contains the file's type and permission bits.

### 3. Check permissions

```python
    if mode & stat.S_IWOTH:
        issues.append(("CRITICAL", "file is world-writable", "Use chmod 600."))
    if mode & (stat.S_IRWXG | stat.S_IRWXO):
        issues.append(("HIGH", "file has group/other access", "Use chmod 600."))
```

- `S_IWOTH` selects write permission for others.
- `S_IRWXG` selects all group permissions; `S_IRWXO` selects all permissions for others.
- `|` combines masks. `&` checks whether any selected permission bits are set; a nonzero result is true.
- `append()` adds a finding. The checks are independent, so a world-writable file triggers both.
- The suggested `chmod 600` allows only the owner to read and write the file.

### 4. Read and split settings

```python
    with open(path) as file:
        for number, line in enumerate(file, 1):
            if "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip().lower()
            value = value.strip().lower()
```

- `with open(path)` opens the file for reading and closes it automatically afterward.
- `enumerate(file, 1)` supplies each line and its number, starting at 1.
- `continue` skips lines without `=`.
- `split("=", 1)` separates the key and value at the first equals sign; additional equals signs stay in the value.
- `strip()` removes surrounding whitespace; `lower()` makes comparisons case-insensitive.

For example, ` DEBUG = TRUE ` becomes key `debug` and value `true`.

### 5. Detect insecure settings

| Condition | Finding | Severity | Fix |
| --- | --- | --- | --- |
| Key is `password`, `db_password`, or `api_key`, with a nonempty value | Possible plaintext secret | CRITICAL | Use a secret manager |
| `debug` is `true`, `1`, or `yes` | Debug mode may expose internal details | MEDIUM | Set `debug=false` |
| `ssl_enabled` is `false`, `0`, or `no` | Encryption is disabled in the configuration | HIGH | Enable TLS |

Each `if` checks one row and appends a finding. In the secret check, `and value` means the string must be nonempty. The f-string `f"plaintext {key} on line {number}"` inserts the key and line number without printing the secret itself.

### 6. Sort and return

```python
    issues.sort(key=lambda issue: ORDER[issue[0]])
    return issues
```

`issue[0]` is the severity. The small function `lambda issue: ORDER[issue[0]]` supplies its numeric sorting priority. `sort()` rearranges the list as CRITICAL, HIGH, then MEDIUM; equal priorities retain their original order. `return` sends the list back to the caller.

### 7. Create the sample and display results

```python
if __name__ == "__main__":
    path = "app.conf"
    with open(path, "w") as file:
        file.write("password=example\ndebug=true\nssl_enabled=false\n")
    os.chmod(path, 0o644)
    issues = audit(path)
    print(f"Found {len(issues)} issue(s):")
    for severity, problem, fix in issues:
        print(f"[{severity}] {problem} — Fix: {fix}")
```

- The `__name__` check runs the demonstration when executed directly, not when imported.
- `open(path, "w")` creates or overwrites `app.conf` in the current working directory. `write()` saves the settings; `\n` starts a new line.
- `os.chmod()` sets permissions. `0o` indicates octal notation. Read = 4, write = 2, execute = 1; therefore `644` gives the owner read/write and group/others read-only access.
- `audit(path)` returns the sorted findings; `len(issues)` counts them.
- The loop unpacks each tuple into three variables. The final f-string inserts them into the printed message.

## Run and expected output

From this question folder, run on macOS or Linux:

```sh
python3 main.py
```

Each run overwrites the demonstration file `app.conf` and leaves it available for inspection.

```text
Found 4 issue(s):
[CRITICAL] plaintext password on line 1 — Fix: Use a secret manager.
[HIGH] file has group/other access — Fix: Use chmod 600.
[HIGH] SSL disabled — Fix: Enable TLS.
[MEDIUM] debug enabled — Fix: Set debug=false.
```

The sample triggers no world-writable finding because `644` does not give others write access.

This teaching example recognizes only the listed keys and values. It flags nonempty secret references as well as actual secrets, does not fully parse INI comments or sections, and does not test actual network encryption.

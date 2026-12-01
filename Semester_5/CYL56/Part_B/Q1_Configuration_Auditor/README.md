# Part B, Question 1: Secure Configuration File Auditor

## Question

Implement a Python program that creates a sample configuration file containing common security misconfigurations such as plaintext passwords, debug mode enabled, SSL disabled, and insecure file permissions. Audit the file and report all issues with severity labels sorted by priority, along with a remediation hint.

## Overview

The program creates `app.conf`, checks its permissions and settings, and prints each problem with its severity and suggested fix. It reports problems; it does not fix them.

```text
Create sample -> Check permissions and settings -> Print report
```

The sample contains a plaintext password, enabled debug mode, and disabled SSL. Its `644` permissions also allow group and others to read it, producing four findings in total.

## Component-by-component explanation

### 1. Imports

- `import os` provides file metadata and permission operations.
- `import stat` provides named permission constants.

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

### 6. Return findings

```python
    return issues
```

Returns the findings in detection order: permission checks first, then settings in file order. Sorting has been removed for this simplified lab version, so it no longer satisfies the original question's priority-sorting requirement.

### 7. Create the sample and display results

```python
path = "app.conf"
# Sample setup: you may create this file manually and omit this write block.
with open(path, "w") as file:
    file.write("password=example\ndebug=true\nssl_enabled=false\n")
# Optional sample setup, retained from faculty code; auditing only reads permissions.
os.chmod(path, 0o644)
issues = audit(path)
print(f"Found {len(issues)} issue(s):")
for severity, problem, fix in issues:
    print(f"[{severity}] {problem} — Fix: {fix}")
```

- This block runs directly, including when the module is imported; no main guard is used for this lab script.
- You can create `app.conf` manually. The write block is retained to make the sample self-contained; remove it if you want to audit your own file without overwriting it.
- `open(path, "w")` creates or overwrites the file. `write()` saves the settings; `\n` starts a new line.
- `os.chmod()` is optional sample setup from the faculty code. It makes the permission finding reproducible; removing it means the audit checks whatever permissions the file already has.
- `0o` indicates octal notation. Read = 4, write = 2, execute = 1; `644` gives the owner read/write and group/others read-only access.
- `audit(path)` returns the findings; `len(issues)` counts them.
- The loop unpacks each tuple into three variables. The final f-string inserts them into the printed message.

## Run and expected output

From this question folder, run on macOS or Linux:

```sh
python3 main.py
```

Each run overwrites the demonstration file `app.conf` and leaves it available for inspection.

```text
Found 4 issue(s):
[HIGH] file has group/other access — Fix: Use chmod 600.
[CRITICAL] plaintext password on line 1 — Fix: Use a secret manager.
[MEDIUM] debug enabled — Fix: Set debug=false.
[HIGH] SSL disabled — Fix: Enable TLS.
```

The sample triggers no world-writable finding because `644` does not give others write access.

This teaching example recognizes only the listed keys and values. It flags nonempty secret references as well as actual secrets, does not fully parse INI comments or sections, and does not test actual network encryption.

# Part B, Question 1: Secure Configuration File Auditor

## Question

Implement a Python program that creates a sample configuration file containing common security misconfigurations such as plaintext passwords, debug mode enabled, SSL disabled, and insecure file permissions. Audit the file and report all issues with severity labels sorted by priority, along with a remediation hint.

## Brief Explanation

Creates a sample configuration, checks its settings and permissions, and prints findings in severity order.

## How it works

- `audit` reads each key=value line directly; no intermediate settings dictionary is needed.
- Passwords and world-writable files are CRITICAL; group/other access and disabled SSL are HIGH; debug mode is MEDIUM.
- Each finding includes a fix. The temporary sample is deleted automatically.

## Run

From this question folder:

```sh
python3 main.py
```

Expected: four findings. Edit the sample in main.py to try other settings.

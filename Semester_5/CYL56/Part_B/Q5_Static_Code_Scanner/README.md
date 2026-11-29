# Part B, Question 5: Static Code Vulnerability Scanner

## Question

Implement a Python tool that scans source code line-by-line using pattern matching to detect common security vulnerabilities such as dangerous function calls, hardcoded credentials, and insecure URLs. Report each finding with its line number and severity level, sorted by priority.

## Brief Explanation

Checks each line of an inert source-code string against a short list of regex rules.

## How it works

- RULES contains severity, description, and pattern. SAMPLE contains the code to inspect; it is never executed.
- eval/exec are CRITICAL; shell commands, pickle.load/loads, and hardcoded credentials are HIGH; HTTP is MEDIUM; input() is LOW.
- Findings include the line number and source line and are sorted by severity, then line number.
- The faculty output omits input(), but its rules detect it. This version reports all seven findings. Regex scanning can produce false positives and miss equivalent code.

## Run

From this question folder:

```sh
python3 main.py
```

Expected: seven findings. Edit SAMPLE or call scan_code with another source string.

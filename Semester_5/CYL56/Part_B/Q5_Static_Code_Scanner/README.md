# Part B, Question 5: Static Code Vulnerability Scanner

## Question

Implement a Python tool that scans source code line-by-line using pattern matching to detect common security vulnerabilities such as dangerous function calls, hardcoded credentials, and insecure URLs. Report each finding with its line number and severity level, sorted by priority.

## Brief Explanation

Scans source text without executing it, reporting line numbers, source snippets, and severity.

## Extensive Explanation

- eval/exec are CRITICAL; shell commands, pickle.load/loads, and hardcoded credentials are HIGH; HTTP URLs are MEDIUM; input() is LOW.
- All patterns run against every line, so one line may produce several findings.
- Results sort by severity, then line number. The default sample produces seven findings.
- The faculty expected-output listing omits input(), although the supplied rules detect it; this version reports it consistently.
- Regex can flag comments or miss equivalent code. This is a teaching scanner, not a full syntax/data-flow analyzer.

## How to Operate/Run the Files

From this question folder:

```sh
python3 main.py
```

Run `python3 main.py` for the inert sample_source.txt fixture, or `python3 main.py /path/to/source.py` to scan another file.

# Part B, Question 2: Software Dependency Vulnerability Checker

## Question

Implement a Python tool that checks a project's installed package versions against a vulnerability database using version range comparison. Report vulnerable packages with CVE details and severity, and list safe packages separately, sorted by priority.

## Brief Explanation

Compares the six sample packages with the faculty teaching database using inclusive minimum/maximum versions.

## How it works

- `version` converts dotted numbers to tuples, padding short versions: 3.13 becomes (3, 13, 0).
- `check_deps` places each package in either the vulnerable or unmatched list, then sorts vulnerabilities by severity.
- PACKAGES and DATABASE are defined at the top of main.py. They reproduce the faculty example and are not a live advisory feed.
- SAFE means no match in this small teaching database, not proof of safety. Only simple numeric versions and one inclusive range per package are used.

## Run

From this question folder:

```sh
python3 main.py
```

Expected: pyyaml (CRITICAL), requests (HIGH), cryptography (MEDIUM), and three unmatched packages. Edit PACKAGES to test other versions.

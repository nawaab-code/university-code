# Part B, Question 2: Software Dependency Vulnerability Checker

## Question

Implement a Python tool that checks a project's installed package versions against a vulnerability database using version range comparison. Report vulnerable packages with CVE details and severity, and list safe packages separately, sorted by priority.

## Brief Explanation

Compares six sample packages against the faculty teaching database and reports three vulnerable and three unmatched packages.

## Extensive Explanation

- `installed_packages.json` and `vulnerabilities.json` reproduce the faculty Part B-2 sample.
- Numeric tuples compare dotted versions; missing minor/patch components are padded with zeros. Supported range conditions are >=, <=, and <.
- Findings are sorted CRITICAL, HIGH, MEDIUM, LOW. The sample flags pyyaml, requests, and cryptography in that order.
- The SAFE section lists numpy, pillow, and boto3. SAFE means no match in this small teaching database, not proof of safety.
- The supplied CVE descriptions and inclusive ranges are classroom fixtures, not independently verified advisory data. The comparator is not a complete PEP 440 implementation.

## How to Operate/Run the Files

From this question folder:

```sh
python3 main.py
```

Expected summary: `3 vulnerable, 3 safe`. Supply a different JSON inventory with `python3 main.py installed_packages.json`.

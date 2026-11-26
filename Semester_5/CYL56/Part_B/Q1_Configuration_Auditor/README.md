# Part B, Question 1: Secure Configuration File Auditor

## Question

Implement a Python program that creates a sample configuration file containing common security misconfigurations such as plaintext passwords, debug mode enabled, SSL disabled, and insecure file permissions. Audit the file and report all issues with severity labels sorted by priority, along with a remediation hint.

## Brief Explanation

Creates and audits a temporary sample config, or audits a supplied file, with severity labels and fixes.

## Extensive Explanation

- The sample uses mode 0644 with a fake password, debug=true, and ssl_enabled=false.
- Plaintext credentials and world-writable permissions are CRITICAL; world-readable permissions and disabled SSL are HIGH; debug mode is MEDIUM.
- Other group/other access is also flagged HIGH. Findings are sorted by severity and do not print secret values.
- The flat key=value parser splits only at the first equals sign. The temporary sample is removed automatically.

## How to Operate/Run the Files

From this question folder:

```sh
python3 main.py
```

Default sample: four findings ordered CRITICAL, HIGH, HIGH, MEDIUM. For another file: `python3 main.py /path/to/config.conf`.

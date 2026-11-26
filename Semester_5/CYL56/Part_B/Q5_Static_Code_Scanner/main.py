from pathlib import Path
import re
import sys

PRIORITY = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3}

RULES = [
    ("CRITICAL", "eval/exec", r"\b(?:eval|exec)\s*\("),
    ("HIGH", "shell command", r"\bos\.system\s*\(|\bshell\s*=\s*True\b"),
    ("HIGH", "hardcoded credential", r"\b(?:password|passwd|api_key|secret)\s*=\s*['\"][^'\"]+['\"]"),
    ("HIGH", "unsafe deserialization", r"\bpickle\.loads?\s*\("),
    ("LOW", "input: validate before use", r"\binput\s*\("),
    ("MEDIUM", "HTTP URL", r"http://[^\s'\"]+"),
]

def scan_code(source):
    findings = []
    for number, line in enumerate(source.splitlines(), 1):
        for severity, label, pattern in RULES:
            if re.search(pattern, line, re.I):
                findings.append((severity, number, label, line.strip()))
    return sorted(findings, key=lambda row: (PRIORITY[row[0]], row[1]))


if __name__ == "__main__":
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("sample_source.txt")
    findings = scan_code(source.read_text())
    print("=== Python SAST Scanner ===")
    print(f"Found {len(findings)} issue(s):")
    for severity, number, label, code in findings:
        print(f"[{severity}] line {number}: {label}")
        print(f"  >> {code[:55]}")

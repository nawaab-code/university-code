import re

ORDER = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3}
RULES = [
    ("CRITICAL", "eval/exec", r"\b(eval|exec)\s*\("),
    ("HIGH", "shell command", r"\bos\.system\s*\(|\bshell\s*=\s*True\b"),
    ("HIGH", "hardcoded credential", r"\b(password|passwd|api_key|secret)\s*=\s*['\"][^'\"]+['\"]"),
    ("HIGH", "unsafe deserialization", r"\bpickle\.loads?\s*\("),
    ("MEDIUM", "HTTP URL", r"http://"),
    ("LOW", "input: validate before use", r"\binput\s*\("),
]
SAMPLE = '''import os, pickle
password = "classroom-example"
SECRET = "example-not-real"
command = input("Enter command: ")
os.system(command)
result = eval(user_input)
endpoint = "http://example.invalid/api"
result = pickle.load(open("data.pkl", "rb"))'''


def scan_code(source):
    findings = []
    for number, line in enumerate(source.splitlines(), 1):
        for severity, label, pattern in RULES:
            if re.search(pattern, line, re.I):
                findings.append((severity, number, label, line.strip()))
    return sorted(findings, key=lambda item: (ORDER[item[0]], item[1]))


if __name__ == "__main__":
    findings = scan_code(SAMPLE)
    print(f"Found {len(findings)} issue(s):")
    for severity, number, label, code in findings:
        print(f"[{severity}] line {number}: {label}\n  >> {code}")

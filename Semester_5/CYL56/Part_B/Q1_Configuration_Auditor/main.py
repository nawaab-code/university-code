from pathlib import Path
import tempfile

ORDER = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2}


def audit(path):
    issues = []
    mode = path.stat().st_mode
    if mode & 0o002:
        issues.append(("CRITICAL", "file is world-writable", "Use chmod 600."))
    if mode & 0o077:
        issues.append(("HIGH", "file has group/other access", "Use chmod 600."))
    for number, line in enumerate(path.read_text().splitlines(), 1):
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        key, value = key.strip().lower(), value.strip().lower()
        if key in ("password", "db_password", "api_key") and value:
            issues.append(("CRITICAL", f"plaintext {key} on line {number}", "Use a secret manager."))
        if key == "debug" and value in ("true", "1", "yes"):
            issues.append(("MEDIUM", "debug enabled", "Set debug=false."))
        if key == "ssl_enabled" and value in ("false", "0", "no"):
            issues.append(("HIGH", "SSL disabled", "Enable TLS."))
    return sorted(issues, key=lambda issue: ORDER[issue[0]])


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "app.conf"
        path.write_text("password=example\ndebug=true\nssl_enabled=false\n")
        path.chmod(0o644)
        issues = audit(path)
        print(f"Found {len(issues)} issue(s):")
        for severity, problem, fix in issues:
            print(f"[{severity}] {problem} — Fix: {fix}")

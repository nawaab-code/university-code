import os
import stat

def audit(path):
    issues = []
    mode = os.stat(path).st_mode
    if mode & stat.S_IWOTH:  # Others can write.
        issues.append(("CRITICAL", "file is world-writable", "Use chmod 600."))
    if mode & (stat.S_IRWXG | stat.S_IRWXO):  # Any group/other access.
        issues.append(("HIGH", "file has group/other access", "Use chmod 600."))
    with open(path) as file:
        for number, line in enumerate(file, 1):
            if "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip().lower()
            value = value.strip().lower()
            if key in ("password", "db_password", "api_key") and value:
                issues.append(("CRITICAL", f"plaintext {key} on line {number}", "Use a secret manager."))
            if key == "debug" and value in ("true", "1", "yes"):
                issues.append(("MEDIUM", "debug enabled", "Set debug=false."))
            if key == "ssl_enabled" and value in ("false", "0", "no"):
                issues.append(("HIGH", "SSL disabled", "Enable TLS."))
    return issues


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

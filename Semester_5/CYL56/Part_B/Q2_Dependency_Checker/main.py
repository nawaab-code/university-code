# Faculty teaching data: these ranges are not a live vulnerability database.
PACKAGES = {"requests": "2.18.4", "pyyaml": "3.13", "numpy": "1.19.0",
            "pillow": "7.0.0", "cryptography": "2.3.1", "boto3": "1.17.0"}
# package: (minimum version, maximum version, CVE, severity, description)
DATABASE = {
    "requests": ("2.18.0", "2.19.1", "CVE-2018-18074", "HIGH", "Credential leak over redirect"),
    "pyyaml": ("3.0.0", "5.3.0", "CVE-2020-1747", "CRITICAL", "Unsafe yaml.load()"),
    "cryptography": ("2.0.0", "2.6.1", "CVE-2018-10903", "MEDIUM", "Finalize after exception"),
    "pillow": ("5.0.0", "6.2.0", "CVE-2019-16865", "HIGH", "DoS via crafted image"),
}
ORDER = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3}


def version(text):
    parts = tuple(map(int, text.split(".")))
    return parts + (0,) * (3 - len(parts))


def check_deps(packages):
    vulnerable, safe = [], []
    for name, installed in packages.items():
        if name in DATABASE:
            low, high, cve, severity, details = DATABASE[name]
            if version(low) <= version(installed) <= version(high):
                vulnerable.append((severity, name, installed, cve, details))
                continue
        safe.append((name, installed))
    vulnerable.sort(key=lambda item: ORDER[item[0]])
    return vulnerable, safe


if __name__ == "__main__":
    vulnerable, safe = check_deps(PACKAGES)
    print(f"Scanning {len(PACKAGES)} packages...")
    for severity, name, installed, cve, details in vulnerable:
        print(f"[{severity}] {name} {installed}: {cve} — {details}")
    print("SAFE (no match in this teaching database):")
    for name, installed in safe:
        print(f"[OK] {name} {installed}")
    print(f"Summary: {len(vulnerable)} vulnerable, {len(safe)} safe")

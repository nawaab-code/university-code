import hashlib
import hmac
import secrets
import string

SPECIALS = "!@#$%"
ALPHABET = string.ascii_letters + string.digits + SPECIALS


def generate(length=14):
    if length < 8:
        raise ValueError("password length must be at least 8")
    while True:
        password = "".join(secrets.choice(ALPHABET) for _ in range(length))
        if all(passed for passed, _ in strength(password)):
            return password


def strength(password):
    return [
        (len(password) >= 8, "Length >= 8"),
        (any(c.isupper() for c in password), "Has uppercase"),
        (any(c.islower() for c in password), "Has lowercase"),
        (any(c.isdigit() for c in password), "Has digit"),
        (any(c in SPECIALS for c in password), "Has special char"),
    ]


def digest(password, salt):
    return hashlib.sha256((salt + password).encode()).hexdigest()


if __name__ == "__main__":
    print("=== Secure Password Manager ===")
    password = generate()
    print("Generated:", password)  # Classroom demo only.
    checks = strength(password)
    print("Strength check:")
    for passed, label in checks:
        print(f"[{'PASS' if passed else 'FAIL'}] {label}")
    print(f"Score: {sum(passed for passed, _ in checks)}/5")
    salt = secrets.token_hex(16)
    stored = digest(password, salt)
    print(f"Salt (first 16 chars): {salt[:16]}...")
    print("Verify correct password:", hmac.compare_digest(digest(password, salt), stored))
    print("Verify wrong password:", hmac.compare_digest(digest("wrongpass", salt), stored))

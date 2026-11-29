import hashlib
import hmac
import secrets
import string

GROUPS = [string.ascii_uppercase, string.ascii_lowercase, string.digits, "!@#$%"]


def generate(length=14):
    if length < 8:
        raise ValueError("password length must be at least 8")
    password = [secrets.choice(group) for group in GROUPS]
    password += [secrets.choice("".join(GROUPS)) for _ in range(length - 4)]
    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def strength(password):
    return [
        (len(password) >= 8, "Length >= 8"),
        (any(c.isupper() for c in password), "Has uppercase"),
        (any(c.islower() for c in password), "Has lowercase"),
        (any(c.isdigit() for c in password), "Has digit"),
        (any(c in "!@#$%" for c in password), "Has special char"),
    ]


def digest(password, salt):
    return hashlib.sha256((salt + password).encode()).hexdigest()


if __name__ == "__main__":
    password = generate()
    print("Generated:", password)  # Classroom demonstration only.
    checks = strength(password)
    for passed, label in checks:
        print(f"[{'PASS' if passed else 'FAIL'}] {label}")
    print(f"Score: {sum(passed for passed, _ in checks)}/5")
    salt = secrets.token_hex(16)
    stored = digest(password, salt)
    print("Salt:", salt)
    print("Verify correct password:", hmac.compare_digest(digest(password, salt), stored))
    print("Verify wrong password:", hmac.compare_digest(digest("wrongpass", salt), stored))

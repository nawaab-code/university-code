# Each event contains: source IP, event name (like Question 4).
EVENTS = [
    ("192.0.2.10", "FAILED_LOGIN"),
    ("192.0.2.10", "FAILED_LOGIN"),
    ("192.0.2.10", "FAILED_LOGIN"),
    ("192.0.2.10", "PORT_SCAN"),
    ("192.0.2.10", "PORT_SCAN"),
    ("192.0.2.10", "BLOCKED_CONNECTION"),
    ("198.51.100.20", "FAILED_LOGIN"),
    ("198.51.100.20", "PORT_SCAN"),
    ("198.51.100.20", "BLOCKED_CONNECTION"),
    ("203.0.113.30", "BLOCKED_CONNECTION"),
]
WEIGHTS = {
    "FAILED_LOGIN": 3,
    "PORT_SCAN": 5,
    "BLOCKED_CONNECTION": 2,
}


def risk(score):
    if score >= 20:
        return "HIGH"
    if score >= 10:
        return "MEDIUM"
    return "LOW"


scores = {}
for ip, event in EVENTS:
    scores[ip] = scores.get(ip, 0) + WEIGHTS[event]

ranked = sorted(scores, key=lambda ip: (-scores[ip], ip))
for ip in ranked:
    print(f"{ip}: score={scores[ip]}, risk={risk(scores[ip])}")
if ranked:
    print(f"ALERT: most dangerous host is {ranked[0]}")

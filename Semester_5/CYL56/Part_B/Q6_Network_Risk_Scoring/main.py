# Each row lists a host followed by its simulated events.
EVENTS = """192.0.2.10 FAILED_LOGIN FAILED_LOGIN FAILED_LOGIN PORT_SCAN PORT_SCAN BLOCKED_CONNECTION
198.51.100.20 FAILED_LOGIN PORT_SCAN BLOCKED_CONNECTION
203.0.113.30 BLOCKED_CONNECTION"""
WEIGHTS = {"FAILED_LOGIN": 3, "PORT_SCAN": 5, "BLOCKED_CONNECTION": 2}


def risk(score):
    if score >= 20:
        return "HIGH"
    if score >= 10:
        return "MEDIUM"
    return "LOW"


scores = {}
for line in EVENTS.splitlines():
    ip, *events = line.split()
    scores[ip] = scores.get(ip, 0) + sum(WEIGHTS[event] for event in events)

ranked = sorted(scores, key=lambda ip: (-scores[ip], ip))
for ip in ranked:
    print(f"{ip}: score={scores[ip]}, risk={risk(scores[ip])}")
if ranked:
    print(f"ALERT: most dangerous host is {ranked[0]}")

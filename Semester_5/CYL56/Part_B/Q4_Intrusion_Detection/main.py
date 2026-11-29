from collections import defaultdict

# Each event contains: source IP, event name, transferred bytes.
EVENTS = [
    ("192.168.1.5", "LOGIN_FAILED", 0),
    ("192.168.1.5", "LOGIN_FAILED", 0),
    ("192.168.1.5", "LOGIN_FAILED", 0),
    ("192.168.1.5", "LOGIN_FAILED", 0),
    ("192.168.1.5", "LOGIN_FAILED", 0),
    ("10.0.0.2", "LOGIN_SUCCESS", 0),
    ("192.168.1.7", "PORT_SCAN", 0),
    ("192.168.1.5", "LOGIN_FAILED", 0),
    ("10.0.0.3", "LOGIN_SUCCESS", 0),
    ("192.168.1.100", "LARGE_TRANSFER", 50_000_000),
]


def analyze_logs(entries):
    failed = defaultdict(int)
    alerts = []
    for ip, event, size in entries:
        if event == "LOGIN_FAILED":
            failed[ip] += 1
            if failed[ip] == 4:
                alerts.append(f"[BRUTE FORCE] IP {ip} — 4 failed logins")
        elif event == "PORT_SCAN":
            alerts.append(f"[PORT SCAN] IP {ip} — port scanning detected")
        elif event == "LARGE_TRANSFER" and size > 10_000_000:
            alerts.append(f"[DATA EXFIL] IP {ip} — {size / 1e6:.1f} MB transferred")
    return alerts


if __name__ == "__main__":
    alerts = analyze_logs(EVENTS)
    print(f"Analyzing {len(EVENTS)} log entries...")
    for alert in alerts:
        print(alert)
    print(f"Total alerts: {len(alerts)}")

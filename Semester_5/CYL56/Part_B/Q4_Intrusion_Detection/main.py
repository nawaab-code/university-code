import csv
from collections import defaultdict
from pathlib import Path
import sys

BRUTE_THRESHOLD = 4
TRANSFER_THRESHOLD = 10_000_000


def analyze_logs(entries):
    failed = defaultdict(int)
    alerts = []
    for row in entries:
        ip, event = row["ip"], row["event"]
        if event == "LOGIN_FAILED":
            failed[ip] += 1
            if failed[ip] == BRUTE_THRESHOLD:
                alerts.append(f"[BRUTE FORCE] IP {ip} — {failed[ip]} failed logins")
        elif event == "PORT_SCAN":
            alerts.append(f"[PORT SCAN] IP {ip} — port scanning detected")
        elif event == "LARGE_TRANSFER" and int(row["bytes"]) > TRANSFER_THRESHOLD:
            alerts.append(f"[DATA EXFIL] IP {ip} — {int(row['bytes']) / 1e6:.1f} MB transferred")
    return alerts


if __name__ == "__main__":
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("sample_log.csv")
    with source.open(newline="") as file:
        entries = list(csv.DictReader(file))
    alerts = analyze_logs(entries)
    print("=== Intrusion Detection Log Analyzer ===")
    print(f"Analyzing {len(entries)} log entries...")
    print("SECURITY ALERTS:")
    for alert in alerts:
        print(alert)
    print(f"Total alerts: {len(alerts)}")

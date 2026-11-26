# Part B, Question 4: Log-Based Intrusion Detection System

## Question

Write a Python program that analyses network log entries and raises alerts for brute-force login attempts, port scanning activity, and large data transfers exceeding a defined threshold. Demonstrate detection of all three threat types from a simulated log dataset.

## Brief Explanation

Analyzes ten simulated CSV events and produces the three alerts shown in the faculty answer.

## Extensive Explanation

- At the fourth LOGIN_FAILED event from an IP, emit one brute-force alert. Later failures do not duplicate it.
- A PORT_SCAN event directly produces a port-scan alert.
- A LARGE_TRANSFER above 10,000,000 bytes produces a data-exfiltration alert; equality does not trigger it.
- The sample has six failures from 192.168.1.5, a scan from 192.168.1.7, and a 50 MB transfer from 192.168.1.100.
- Alerts follow event order. This demonstration counts the entire file, without a time window.

## How to Operate/Run the Files

From this question folder:

```sh
python3 main.py
```

Expected: BRUTE FORCE, PORT SCAN, DATA EXFIL (50.0 MB), then `Total alerts: 3`. Another CSV can be passed as the first argument; retain header `ip,event,port,bytes`.

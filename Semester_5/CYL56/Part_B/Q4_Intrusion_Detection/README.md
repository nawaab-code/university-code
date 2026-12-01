# Part B, Question 4: Log-Based Intrusion Detection System

## Question

Write a Python program that analyses network log entries and raises alerts for brute-force login attempts, port scanning activity, and large data transfers exceeding a defined threshold. Demonstrate detection of all three threat types from a simulated log dataset.

## Brief Explanation

Checks ten sample events for repeated login failures, a port scan, and a large transfer.

## How it works

- EVENTS is a list of (IP, event, byte count) tuples. No CSV parser is required.
- The fourth failed login from an IP triggers one brute-force alert; later failures do not repeat it.
- PORT_SCAN triggers a scan alert. LARGE_TRANSFER triggers an alert only above 10,000,000 bytes.
- The program processes the whole sample without a time window and prints alerts in event order.

## Run

From this question folder:

```sh
python3 main.py
```

Expected: three alerts, including a 50000000-byte transfer. Edit EVENTS to test other inputs.

# Part B, Question 6: Network Threat Monitoring and Risk Scoring

## Question

Build a Python program that processes simulated network events, computes a weighted threat score per IP address based on failed attempts, port scans, and blocked connections, and classifies each host as LOW, MEDIUM, or HIGH risk. Output a ranked report and issue an alert for the most dangerous host.

## Brief Explanation

Adds event weights per host, ranks the hosts, and labels their risk.

## How it works

- Like Question 4, EVENTS is a list of tuples with one simulated event per row: `(source_ip, event_name)`. This question does not need the transferred-bytes field used in Question 4.
- The loop unpacks each tuple into `ip` and `event`, then adds `WEIGHTS[event]` to that IP's running score. `scores.get(ip, 0)` starts a newly encountered IP at zero.
- Weights: failed login 3, port scan 5, blocked connection 2. Scores accumulate for each IP.
- `risk` returns HIGH at 20+, MEDIUM at 10-19, and LOW below 10. The highest score appears first.

## Run

From this question folder:

```sh
python3 main.py
```

Expected scores: 21 (HIGH), 10 (MEDIUM), 2 (LOW). The alert names 192.0.2.10. Edit EVENTS or WEIGHTS to experiment.

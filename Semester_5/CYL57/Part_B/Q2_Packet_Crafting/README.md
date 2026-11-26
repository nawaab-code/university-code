# B2 — Custom packets and firewall behavior

## 1. Question

Send crafted TCP, UDP, and ICMP packets from Kali to an Ubuntu firewall target. Use Wireshark to inspect protocol headers, TCP flags, replies, and drops.

## 2. Brief explanation

The short [`packet_lab.py`](packet_lab.py) script uses Scapy as in the faculty procedure. It also sends a TCP SYN to port 80, which the handout asks students to observe. Capture once before applying the lab rules and once after so you can compare the same probes.

## 3. What to look for

| Probe | Wireshark display filter | Expected observation |
| --- | --- | --- |
| ICMP echo request | `icmp.type == 8 or icmp.type == 0` | Echo reply before the ICMP rule. The DROP rule suppresses the reply. |
| TCP SYN to port 80 | `tcp.port == 80` | SYN-ACK with a reachable listener before the rule. The UFW deny rule silently drops the new SYN. |
| TCP SYN to port 22 | `tcp.port == 22` | SYN-ACK if SSH is listening and allowed. Kali may send an RST because the raw SYN has no matching local socket. |
| TCP NULL and FIN to port 22 | `tcp.dstport == 22 and (tcp.flags == 0x000 or tcp.flags == 0x001)` | Inspect the outgoing flags. Any reply depends on the TCP stack and firewall. |
| UDP with `TestUDP` to port 53 | `udp.dstport == 53` | Inspect the UDP payload. A raw test payload may get no reply even if delivered. |
| TCP PSH/ACK with `HelloFromScapy` to port 80 | `tcp.dstport == 80 and tcp.flags.push == 1 and tcp.flags.ack == 1` | Inspect the payload on the Kali side. This is a standalone segment with no established TCP session. |

A timeout alone leaves the cause uncertain. Correlate port-80 drops with UFW block messages and ICMP drops with the counter on the inserted rule.

## 4. Procedure

1. Set up the [isolated VM network](../../README.md#isolated-vm-network). Kali needs Wireshark and Scapy (`sudo apt install python3-scapy`). Ubuntu needs UFW, `iptables`, OpenSSH Server, and a temporary listener on TCP 80. Use a disposable Ubuntu VM and record its initial firewall state with `sudo ufw status verbose`.
2. On Ubuntu, start SSH if needed and verify that both ports are listening. If no service is already listening on TCP 80, run the OpenBSD Netcat listener in its own terminal.

   ```bash
   sudo systemctl start ssh
   sudo nc.openbsd -lk 192.168.56.20 80
   ```

   In another terminal, run `sudo ss -ltnp` to check ports 22 and 80.
3. Start Wireshark on Kali's lab interface. Run the script from this folder as the baseline. Use a lab configuration that allows incoming ICMP and both TCP ports during the baseline. Check with `ping -c 2 192.168.56.20` and `nc -vz -w 3 192.168.56.20 80`.

   ```bash
   sudo python3 packet_lab.py 192.168.56.20
   ```

   Stop and save this baseline capture.

4. On the Ubuntu VM console, add the test rules. Check `sudo ufw status numbered` for an earlier rule that would allow port 80 and take precedence.

   ```bash
   sudo ufw allow 22/tcp
   sudo ufw deny 80/tcp
   sudo ufw enable
   sudo ufw logging on
   sudo iptables -I INPUT 1 -p icmp --icmp-type echo-request -j DROP
   ```

5. Start a new capture and run the same script. From Kali, also try `ping -c 2 192.168.56.20`, `nc -vz -w 3 192.168.56.20 80`, and `nc -vz -w 3 192.168.56.20 22`. An actual SSH login on port 22 is an additional check. Stop and save this capture. Repeat the display filters above and record the before/after frame numbers.
6. On Ubuntu, inspect the ICMP rule's packet counter with `sudo iptables -L INPUT -n -v --line-numbers`. Check `sudo tail -f /var/log/ufw.log` or `sudo journalctl -k -g 'UFW BLOCK'` for blocked port-80 traffic, according to the VM's logging setup.
7. Remove the inserted rule with `sudo iptables -D INPUT -p icmp --icmp-type echo-request -j DROP`. Remove only the UFW rules added for this exercise using `sudo ufw delete deny 80/tcp` and `sudo ufw delete allow 22/tcp`. Return UFW and its logging to their prior state and stop the temporary Netcat listener.

[Faculty handout for Experiment 2](https://docs.google.com/document/d/1j7_I0WOPw_ETjCBROlVjE_nl5q95Ida_/edit)

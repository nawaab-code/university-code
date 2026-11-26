# B5 — UDP broadcast with Wireshark

## 1. Question

Send UDP packets from Kali to broadcast address `255.255.255.255`. Receive them on Ubuntu and inspect the traffic in Wireshark.

## 2. Brief explanation

The sender enables `SO_BROADCAST` and sends five discovery messages, one second apart, to UDP port 4000. The listener binds to all local IPv4 interfaces on that port and prints each message and its sender address. Both scripts use only Python's standard library.

## 3. What to look for

Use display filter `udp.port == 4000`. Verify the source is Kali's lab IP, the destination is `255.255.255.255`, and the destination port is 4000. The payloads are `DEVICE_DISCOVERY_0` through `DEVICE_DISCOVERY_4`. UDP has no handshake, acknowledgments or guaranteed delivery; the receiver does not send a reply.

## 4. Procedure

1. Connect Kali and Ubuntu to the same [isolated VM network](../../README.md#isolated-vm-network). Use Python 3 on both VMs and Wireshark on Kali. Broadcasts stay on the local network and are not forwarded by routers.
2. On Ubuntu, if UFW is active, allow the receiver port:

   ```bash
   sudo ufw allow 4000/udp
   sudo ufw status
   ```

3. From this question's folder on Ubuntu, start the listener before sending:

   ```bash
   python3 broadcast_listener.py
   ```

4. On Kali, start Wireshark on the internal network interface. From this question's folder run:

   ```bash
   python3 broadcast_sender.py
   ```

5. Confirm the five messages appear on Ubuntu. Stop the capture, apply `udp.port == 4000`, and record the frame numbers, IP addresses, ports and payloads. If nothing arrives, check the selected interface, shared internal network and firewall rule.
6. Stop the listener with **Ctrl+C**. Remove the firewall rule if you added it with `sudo ufw delete allow 4000/udp`.

Source: `Part B-Experiment 5.docx` in the project's Faculty Answers Drive folder. The listener indentation and quotation marks in the handout are corrected here.

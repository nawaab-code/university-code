# B4 — TCP connection with Netcat

## 1. Question

Use Kali as a TCP client and Ubuntu as a TCP server. Exchange messages over Netcat in a closed internal network and capture connection setup, data transfer, and termination with Wireshark.

## 2. Brief explanation

Netcat opens a TCP byte stream between the machines. The capture shows the three-way handshake, the plaintext sent in both directions, and the closing sequence.

## 3. What to look for

| Stage | Expected packets |
| --- | --- |
| Setup | Kali SYN → Ubuntu SYN-ACK → Kali ACK. |
| Transfer | TCP segments carrying `hello ubuntu` and `hello kali`. Use **Follow → TCP Stream** to read the full exchange. |
| Termination | Each side sends a FIN and acknowledges its peer's FIN during a graceful close. An ACK can share a packet with a FIN. |

Record frame numbers and directions for the handshake, both messages, and each FIN. Use `tcp.flags.fin == 1` to find the closing packets or `tcp.flags.reset == 1` to look for an abortive close.

## 4. Procedure

1. Set up the [isolated VM network](../../README.md#isolated-vm-network). Install `netcat-openbsd` on both VMs and Wireshark on Kali. Check the IPs and verify that each VM can ping the other before starting.
2. On Kali, start Wireshark on the lab interface and apply the display filter `tcp.port == 5000`.
3. If UFW is active on Ubuntu, run `sudo ufw allow from 192.168.56.10 to any port 5000 proto tcp`. Start the listener on Ubuntu.

   ```bash
   nc.openbsd -N -lv 192.168.56.20 5000
   ```

4. On Kali, connect to the Ubuntu listener.

   ```bash
   nc.openbsd -Nv 192.168.56.20 5000
   ```

5. Type `hello ubuntu` and press Enter on Kali. Type `hello kali` and press Enter on Ubuntu. Confirm each line appears on the other VM.
6. At an empty input line, press **Ctrl+D** on Kali, then on Ubuntu if the server is still running. The OpenBSD `-N` option closes the sending half of the connection at EOF, making the FIN exchange easy to capture. Use **Ctrl+C** if a session remains open.
7. Stop Wireshark and examine the handshake, payload, and teardown. If you added the firewall rule, remove it with `sudo ufw delete allow from 192.168.56.10 to any port 5000 proto tcp`.

[Faculty handout for Experiment 4](https://docs.google.com/document/d/1wU9BWNviJBYHJZ3G6OAuM2zSsuBHsSV8/edit) · [Ubuntu Netcat manual](https://manpages.ubuntu.com/manpages/jammy/man1/nc.openbsd.1.html)

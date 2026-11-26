# B1 — FTP login capture with Wireshark

## 1. Question

Capture the FTP login between a Kali client and an Ubuntu server. Identify the username, password, and server responses in Wireshark.

## 2. Brief explanation

Plain FTP carries its control commands on TCP port 21. The client sends the username in a `USER` command and the password in a `PASS` command. Both are readable in the capture, so use a disposable account and a throwaway password on the isolated lab network.

## 3. What to look for

| Direction | FTP command or response | Meaning |
| --- | --- | --- |
| Kali → Ubuntu | `USER ftpuser` | The client submits the username. |
| Ubuntu → Kali | `331` | The server asks for a password. |
| Kali → Ubuntu | `PASS` with the test password | The client submits the password in cleartext. |
| Ubuntu → Kali | `230` | Login succeeded. |

Record the four frame numbers in order. If packets from several sessions appear, right-click the login packet and choose **Follow → TCP Stream** to isolate the exchange.

## 4. Procedure

1. Set up the [isolated VM network](../../README.md#isolated-vm-network). Before disconnecting the VMs from the internet, run `sudo apt install vsftpd` on Ubuntu and install a command-line `ftp` client on Kali.
2. On Ubuntu, verify that `local_enable=YES` is active in `/etc/vsftpd.conf`. Start the service and create the test account. If you changed the configuration of a running service, restart it. The faculty procedure also enables the service at boot for repeated lab sessions.

   ```bash
   sudo systemctl start vsftpd
   sudo systemctl enable vsftpd
   sudo adduser ftpuser
   sudo ss -ltnp 'sport = :21'
   ```

3. If UFW is active and blocks FTP, allow port 21 from Kali's lab IP.

   ```bash
   sudo ufw allow from 192.168.56.10 to any port 21 proto tcp
   ```

4. Start Wireshark on Kali's internal interface. From Kali, run `ftp 192.168.56.20`, enter `ftpuser` and the test password at the prompts, optionally run `pwd`, and exit with `bye`.
5. Stop the capture. Apply the display filter `ftp` or `tcp.port == 21`. Expand the FTP fields for the two commands and the two responses above. Save the capture locally as it contains the test password.
6. Remove the test account with `sudo deluser ftpuser`. If you added the UFW rule, remove it with `sudo ufw delete allow from 192.168.56.10 to any port 21 proto tcp`. If the service was enabled for this exercise, stop and disable it with `sudo systemctl disable --now vsftpd`.

[Faculty handout for Experiment 1](https://docs.google.com/document/d/19gSGMa5QWVVtxyxlUmPcNIKA_DEqhyYh/edit)

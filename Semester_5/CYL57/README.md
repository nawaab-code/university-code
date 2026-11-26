# CYL57 - Cryptography and Network Security Laboratory

Part A contains Java solutions for the [course syllabus](syllabus.pdf). Part B follows the faculty handout numbering for Experiments 1–5, which differs from the syllabus. The main faculty experiments are implemented with short code; the optional “Modifications” and additional 10 September exercises are outside this set.

## Part A - Java

| Question | Topic | Solution |
| --- | --- | --- |
| A1 | Caesar cipher with a user-defined shift; encryption/decryption | [Caesar cipher](Part_A/Q1_Caesar_Cipher/README.md) |
| A2 | Playfair cipher with a 5 x 5 matrix | [Playfair cipher](Part_A/Q2_Playfair_Cipher/README.md) |
| A3 | Password-based DES-CBC encryption/decryption | [DES](Part_A/Q3_DES/README.md) |
| A4 | Password-derived AES-128 with PBKDF2 and CBC | [AES-128](Part_A/Q4_AES/README.md) |
| A5 | RSA key generation, public-key encryption, private-key decryption | [RSA](Part_A/Q5_RSA/README.md) |

Requires a JDK, Java 11 or later. No external Java dependencies. Open the question folder, compile its `.java` file with `javac`, and run the class using `java`. Each README gives exact commands and input. The programs use standard crypto libraries where the syllabus permits them, keeping code short and reproducible.

## Part B - Wireshark and Linux lab tools

| Experiment | Topic | Procedure |
| --- | --- | --- |
| B1 | FTP login and plaintext credentials | [FTP login](Part_B/Q1_FTP_Login/README.md) |
| B2 | Crafted TCP, UDP, and ICMP probes and UFW behavior | [Packet crafting](Part_B/Q2_Packet_Crafting/README.md) |
| B3 | SSH key exchange, encryption, and authentication | [SSH](Part_B/Q3_SSH_Analysis/README.md) |
| B4 | TCP setup, data transfer, and teardown with Netcat | [TCP with Netcat](Part_B/Q4_TCP_Netcat/README.md) |
| B5 | UDP broadcast discovery messages | [UDP broadcast](Part_B/Q5_UDP_Broadcast/README.md) |

B1–B5 use the Kali and Ubuntu VMs described by the faculty. Each README provides the procedure, Wireshark filters, and the expected observations to compare with your capture. Packet captures and logs are ignored by Git.

### Isolated VM network

1. Install the packages listed for your experiment while the VMs still have internet access.
2. In VirtualBox, open **Settings → Network** for each VM. Enable an adapter, set **Attached to** to **Internal Network**, and use the same name, `LabNetwork`, on every VM. Disconnect NAT and bridged adapters for the experiment.
3. On each VM, run `ip -br address` (or `ifconfig`) to identify the lab interface and its IPv4 address. The examples use Kali at `192.168.56.10/24` and Ubuntu at `192.168.56.20/24`. If the internal network has no DHCP, assign the addresses manually. For example, on Kali, replace `eth0` with the actual lab interface before running these commands. Use `192.168.56.20/24` on Ubuntu.

   ```bash
   sudo ip link set eth0 up
   sudo ip addr add 192.168.56.10/24 dev eth0
   ```

4. Check connectivity with `ping -c 2 192.168.56.20` from Kali before applying any block rules. In Wireshark, choose the interface with the lab IP and start capturing before generating traffic.

[Faculty lab answers](https://drive.google.com/drive/folders/17ZIq6CtyZw_C6iCw1OmcnbNWf8y04jX7)

## Verification

From this course directory, run the existing offline checks with Python 3 and a JDK that supports `javac --release 11`. The test runner uses the Python standard library. Part B's lab procedures use Linux network tools. B2 requires Scapy (`sudo apt install python3-scapy` on Kali, or `python3 -m pip install -r requirements.txt` in a virtual environment). B5 uses only the Python standard library.

```bash
python3 -m unittest discover -s tests -v
```

The checks cover the Java cipher solutions, the question folders, and crafted packet fields and UDP broadcast behavior. Live Wireshark captures and firewall results are verified by performing the experiments in the VMs.

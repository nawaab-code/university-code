import sys
import time
from scapy.all import ICMP, IP, TCP, UDP, Raw, send


def main(target):
    packets = [
        ICMP(),
        TCP(dport=80, flags="S"),
        TCP(dport=22, flags="S"),
        TCP(dport=22, flags=0),
        TCP(dport=22, flags="F"),
        UDP(dport=53) / Raw(load="TestUDP"),
        TCP(dport=80, flags="PA") / Raw(load="HelloFromScapy"),
    ]
    for packet in packets:
        send(IP(dst=target) / packet, verbose=False)
        time.sleep(1)
    print("Experiment completed.")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "192.168.56.20")

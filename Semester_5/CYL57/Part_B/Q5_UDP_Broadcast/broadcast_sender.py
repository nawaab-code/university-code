import socket
import time


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        for i in range(5):
            message = f"DEVICE_DISCOVERY_{i}".encode()
            sock.sendto(message, ("255.255.255.255", 4000))
            print("[Sent]", message)
            time.sleep(1)


if __name__ == "__main__":
    main()

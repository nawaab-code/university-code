import socket


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.bind(("", 4000))
        print("Listening for broadcast packets...")
        try:
            while True:
                data, address = sock.recvfrom(1024)
                print(f"Broadcast from {address}: {data.decode()}")
        except KeyboardInterrupt:
            print("Listener stopped manually.")


if __name__ == "__main__":
    main()

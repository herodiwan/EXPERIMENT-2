"""Experiment 2: DNS Client using TCP sockets."""

import socket

HOST = "127.0.0.1"
PORT = 5000


def run_dns_client():
    """Connect to the DNS server, send a domain query, and print the result."""
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect((HOST, PORT))
        domain = input("Enter domain name: ").strip()
        client_socket.sendall(domain.encode("utf-8"))

        response = client_socket.recv(4096).decode("utf-8")
        print("\nDNS Resolution Result:")
        print(response)
    except ConnectionRefusedError:
        print("Error: DNS server is not running.")
    except OSError as error:
        print("Network error:", error)
    finally:
        client_socket.close()


if __name__ == "__main__":
    run_dns_client()

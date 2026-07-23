#!/usr/bin/python3
print("scanner")
import socket

ip_scanner = input("Enter the domain name: ")

try:
    ip = socket.gethostbyname(ip_scanner)
    print("IP address:", ip)
except Exception:
    print("EROR")
else:
    for port in range(1, 65536):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((ip, port))
        if result == 0:
            print("port_open", port)
        else:
            print("no_openport", port)
        sock.close()
finally:
    print("thank you")


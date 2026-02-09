import socket

def scan_port(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    try:
        s.connect((ip, port))
        status = "OPEN"
    except:
        status = "CLOSED"
    finally:
        s.close()

    print(f"[{status}] Port {port}")

target = input("Enter target IP or domain: ")

try:
    ip = socket.gethostbyname(target)
except:
    print("Invalid target")
    exit()

start_port = int(input("Enter start port: "))
end_port = int(input("Enter end port: "))

print(f"\nScanning {target} ({ip}) from {start_port} to {end_port}\n")

for port in range(start_port, end_port + 1):
    scan_port(ip, port)

print("\nScan complete.")

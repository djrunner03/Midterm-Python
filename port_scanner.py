
"""
Python Networking Midterm
Part 2: Python Port Scanner

This program scans authorized targets
to identify open and closed TCP ports.
"""

import socket
import time
from datetime import datetime

# Display the scan start time
print("=" * 50)
print("PYTHON PORT SCANNER")
print("=" * 50)

start_time = time.time()

print("Scan started:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

# Authorized scan targets
AUTHORIZED_TARGETS = {
    "1": "127.0.0.1",
    "2": "scanme.nmap.org"
}

print("\nSelect a target to scan:")
print("1. Localhost (127.0.0.1)")
print("2. scanme.nmap.org")

choice = input("\nEnter your choice (1 or 2): ").strip()

# Validate the user's selection
if choice not in AUTHORIZED_TARGETS:
    print("Invalid selection. Please choose 1 or 2.")
    exit()

target = AUTHORIZED_TARGETS[choice]

print(f"\nSelected target: {target}")

# Ask the user for the starting port
try:
    start_port = int(input("\nEnter starting port (1-65535): "))

    # Ask the user for the ending port
    end_port = int(input("Enter ending port (1-65535): "))

    # Validate the port range
    if not (1 <= start_port <= 65535):
        raise ValueError("Starting port must be between 1 and 65535.")

    if not (1 <= end_port <= 65535):
        raise ValueError("Ending port must be between 1 and 65535.")

    if start_port > end_port:
        raise ValueError("Starting port cannot be greater than ending port.")

    print(f"\nPorts selected: {start_port} through {end_port}")

except ValueError as error:
    print(f"Invalid port range: {error}")
    exit()

# Scan each port in the selected range
def scan_ports(target, start_port, end_port):

    open_ports = []
    closed_ports = []

    print(f"\nScanning {target}...")
    print("-" * 40)

    for port in range(start_port, end_port + 1):

        # Create a TCP socket for each port
        scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # Set a short timeout
        scanner.settimeout(0.5)

        try:
            # Attempt to connect to the target port
            result = scanner.connect_ex((target, port))

            if result == 0:
                print(f"Port {port}: OPEN")
                open_ports.append(port)
            else:
                print(f"Port {port}: CLOSED")
                closed_ports.append(port)

        except socket.gaierror:
            print("Unable to resolve hostname.")
            break

        except OSError as error:
            print(f"Network error on port {port}: {error}")

        finally:
            scanner.close()
            time.sleep(0.05)

    print("\nScan Results")
    print("-" * 40)
    print("Open ports:", open_ports)
    print("Closed ports:", len(closed_ports))

# Start timing immediately before the scan
start_time = time.time()

# Start the scan
scan_ports(target, start_port, end_port)

# Calculate total scan duration
end_time = time.time()
duration = end_time - start_time

print("\n" + "=" * 50)
print("SCAN COMPLETE")
print("=" * 50)
print(f"Scan finished: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Total scan duration: {duration:.2f} seconds")

from concurrent.futures import ThreadPoolExecutor
import socket

def scan_port(target, port):
    try:
        sock = socket.socket()
        sock.settimeout(1)
        result = sock.connect_ex((target, port))
        return result == 0
    except:
        return False

def scan_ports(target, ports):
    open_ports = []
    total = len(ports)
    scanned = 0

    def worker(port):
        nonlocal scanned
        if scan_port(target, port):
            open_ports.append(port)
        
        scanned += 1
        print(f"\rScanning: {scanned}/{total}", end="")

    with ThreadPoolExecutor(max_workers=100) as executor:
        executor.map(worker, ports)

    print("\nScan complete!")
    return open_ports
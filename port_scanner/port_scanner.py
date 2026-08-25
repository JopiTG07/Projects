import socket
from concurrent.futures import ThreadPoolExecutor
import threading
from tqdm import tqdm

open_ports = []
lock = threading.Lock()

def scan_ports(host, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)
    result = sock.connect_ex((host, port))
    if result == 0:
        try:
            service = socket.getservbyport(port)
        except OSError:
            service = "unknown"
        with lock:
            open_ports.append((port, service))
    sock.close()
    
def threaded_scan(host, start_port, end_port, max_threads=100):
    with ThreadPoolExecutor(max_workers=max_threads) as executor:
        for port in range(start_port, end_port + 1):
            executor.submit(scan_ports, host, port)

if __name__ == "__main__":
    host = input("Target IP or hostname: ")
    start = int(input("Start port: "))
    end = int(input("End port: "))
    
    print(f"Scanning ports {start} to {end} on {host}...")
    threaded_scan(host, start, end)
    print("\nOpen ports:")
    for port, service in sorted(open_ports):
        print(f"  Port {port}: {service}")
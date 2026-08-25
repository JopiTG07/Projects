import socket
from concurrent.futures import ThreadPoolExecutor
import threading

open_ports = []
lock = threading.Lock()

def scan_ports(host, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)
    result = sock.connect_ex((host, port))
    if result == 0:
        open_ports.append(port)
        print(f"Port {port} is open")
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
    print(f"Open ports: {open_ports}")
    

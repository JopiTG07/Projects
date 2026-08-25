import socket

def scan_ports(host, start_port, end_port):
    open_ports = []
    for port in range(start_port, end_port + 1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((host, port))
        if result == 0:
            open_ports.append(port)
            print(f"Port {port} is open")
        sock.close()
    return open_ports

if __name__ == "__main__":
    host = input("Target IP or hostname: ")
    start = int(input("Start port: "))
    end = int(input("End port: "))
    
    print(f"Scanning ports {start} to {end} on {host}...")
    open_ports = scan_ports(host, start, end)
    print(f"Open ports: {open_ports}")
    

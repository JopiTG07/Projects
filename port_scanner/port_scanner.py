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
    target = "127.0.0.1"
    print(f"Scanne {target}...")
    offene = scan_ports(target, 1, 9000)
    print(f"\nFertig! Offene Ports: {offene}")
    

import socket

def check_port(host, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    result = sock.connect_ex((host, port))
    sock.close()
    return result == 0

if check_port("127.0.0.1", 8000):
    print("Port 80 is open")
else:
    print("Port 80 is closed")
    

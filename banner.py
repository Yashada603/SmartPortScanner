import socket

def grab_banner(target, port):
    try:
        sock = socket.socket()
        sock.settimeout(2)
        sock.connect((target, port))

        if port == 80:
            sock.send(b"GET / HTTP/1.1\r\nHost: test\r\n\r\n")
        else:
            sock.send(b"\r\n")

        banner = sock.recv(1024).decode(errors="ignore").strip()
        return banner if banner else "No Banner"
    except:
        return "Unknown"
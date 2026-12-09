import socket


def read_line(conn):
    data = b""
    while b"\n" not in data:
        chunk = conn.recv(1024)
        if not chunk:
            break
        data += chunk
    return data.decode(errors="ignore").strip()


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 2323))
server.listen()
print("Listening on port 2323")

while True:
    conn, addr = server.accept()
    print(f"Connection from {addr}")
    conn.settimeout(30)
    try:
        conn.sendall(b"Ubuntu 18.04 LTS\r\n\r\nlogin: ")
        username = read_line(conn)
        conn.sendall(b"Password: ")
        password = read_line(conn)
        conn.sendall(b"\r\nLogin incorrect\r\n")
        print(f"Login attempt: {username} / {password}")
    except OSError as e:
        print(f"{addr} dropped: {e}")
    finally:
        conn.close()

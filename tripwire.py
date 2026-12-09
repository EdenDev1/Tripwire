import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 2323))
server.listen()
print("Listening on port 2323")

while True:
    conn, addr = server.accept()
    print(f"Connection from {addr}")
    conn.close()

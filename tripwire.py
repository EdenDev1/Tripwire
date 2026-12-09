# TRIPWIRE - a tiny fake-Telnet honeypot
# Logs every login attempt to tripwire.log as JSON lines

import socket
import json
from datetime import datetime, timezone
import threading

# Only one thread can write to the log file at a time
log_lock = threading.Lock()


# READ ONE LINE FROM THE VISITOR
# Collects bytes until Enter is pressed (or 256 bytes max)
def read_line(conn):
    data = b""
    while b"\n" not in data:
        chunk = conn.recv(1024)
        if not chunk:
            break
        data += chunk
        if len(data) > 256:
            break
    return data.decode(errors="ignore").strip()


# SAVE AN EVENT TO THE LOG FILE
def log_event(event, addr, username="", password=""):
    entry = {
        "time": datetime.now(timezone.utc).isoformat(),
        "event": event,
        "ip": addr[0],
        "port": addr[1],
        "username": username,
        "password": password,
    }
    with log_lock:
        with open("tripwire.log", "a", encoding="utf-8") as f:
            f.write(json.dumps(entry) + "\n")
    print(entry)


# HANDLE ONE VISITOR
# Shows a fake login, records what they type, always rejects them
def handle_client(conn, addr):
    log_event("connect", addr)
    conn.settimeout(30)
    try:
        conn.sendall(b"Ubuntu 18.04 LTS\r\n\r\nlogin: ")
        username = read_line(conn)
        conn.sendall(b"Password: ")
        password = read_line(conn)
        conn.sendall(b"\r\nLogin incorrect\r\n")
        log_event("login", addr, username, password)
    except OSError as e:
        log_event("dropped", addr)
        print(f"{addr} dropped: {e}")
    finally:
        conn.close()


# START THE SERVER
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 2323))
server.listen()
print("Listening on port 2323")

# MAIN LOOP - give each visitor their own thread
while True:
    conn, addr = server.accept()
    thread = threading.Thread(target=handle_client,
                              args=(conn, addr), daemon=True)
    thread.start()

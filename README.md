# Tripwire

A small Telnet honeypot written in Python. It pretends to be an old Ubuntu server, shows a login prompt, records every username and password that gets tried, and always rejects the login. A separate script reads the log and shows the most common passwords, usernames and IPs, and flags brute-force attempts.

I built this as my first GitHub project to learn socket programming and to see what kind of passwords bots actually try.

## Features

- Fake Telnet login prompt with an old Ubuntu banner
- Logs every connection, login attempt and dropped connection as JSON
- Handles multiple connections at the same time using threads
- 30 second timeout and a 256 byte input limit so one connection can't tie it up
- Stats script that shows top passwords, usernames and source IPs
- Brute-force detection (5 or more attempts from one IP within 60 seconds)
- No external libraries, only the Python standard library

## How it works

1. `tripwire.py` listens on port 2323.
2. When someone connects, it sends a fake banner and a `login:` prompt.
3. It reads the username and password, replies with `Login incorrect`, and closes the connection.
4. Each event is written to `tripwire.log` as one line of JSON.
5. `stats.py` reads the log and prints a summary.

Nothing the visitor types is ever run. It is only saved to the log.

## Usage

Requires Python 3.

Start the honeypot:

```
py tripwire.py
```

Connect to it from another terminal:

```
telnet localhost 2323
```

On Windows the Telnet client is turned off by default. Turn it on in "Turn Windows features on or off" by ticking Telnet Client.

View the stats:

```
py stats.py
```

On Linux or macOS use `python3` instead of `py`.

## Example output

A line from `tripwire.log`:

```json
{"time": "2026-12-09T08:40:12.345678+00:00", "event": "login", "ip": "127.0.0.1", "port": 54321, "username": "root", "password": "admin"}
```

Output from `stats.py` after some testing:

```
Total events: 14
Login attempts: 6

Top passwords:
     3  admin
     2  1234
     1  password

Top usernames:
     4  root
     2  admin

Top attacker IPs:
     7  127.0.0.1

Brute-force alerts:
  ⚠ 127.0.0.1: 6 attempts in 60s (from 2026-12-09 08:40:12.345678+00:00)
```

## Project files

| File | Description |
|------|-------------|
| `tripwire.py` | The honeypot server |
| `stats.py` | Reads the log and prints a summary |
| `tripwire.log` | Created when the honeypot runs (not uploaded to GitHub) |

## Safety

- This is a low-interaction honeypot. It never gives anyone a shell and never runs anything they send.
- By default it only listens on `127.0.0.1`, so only your own computer can reach it.
- If you expose it to the internet, run it on a separate machine or VPS, not on a computer with anything important on it.
- `tripwire.log` is in `.gitignore` because it contains IP addresses.

Only run this on networks and machines you own or have permission to use.

## What I learned

- How TCP sockets work (bind, listen, accept, send, receive)
- Why you have to buffer input when reading from a network connection
- Handling disconnects and timeouts with try/except
- Using threads to handle more than one client at a time
- Race conditions and why the log file needs a lock
- Basic log analysis and detecting brute-force patterns

## Roadmap

- Discord alerts when a brute-force attempt is detected
- Command line options for the port, banner and log file
- Docker support
- Sending logs to Wazuh with custom detection rules
- A Modbus/TCP mode to act like an industrial device

## License

MIT
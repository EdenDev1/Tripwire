import json
from collections import Counter
from datetime import datetime

THRESHOLD = 5
WINDOW = 60  # seconds

events = []
with open("tripwire.log", encoding="utf-8") as f:
    for line in f:
        events.append(json.loads(line))

print(f"Total events: {len(events)}")

logins = []
for e in events:
    if e["event"] == "login":
        logins.append(e)

print(f"Login attempts: {len(logins)}")

# TOP PASSWORDS
passwords = Counter()
for e in logins:
    passwords[e["password"]] += 1

print("\nTop passwords:")
for password, count in passwords.most_common(5):
    print(f"  {count:>4}  {password}")

# TOP USERNAMES
usernames = Counter()
for e in logins:
    usernames[e["username"]] += 1

print("\nTop usernames:")
for username, count in usernames.most_common(5):
    print(f"  {count:>4}  {username}")

# TOP IPS
ips = Counter()
for e in events:
    if e["event"] == "connect":
        ips[e["ip"]] += 1

print("\nTop attacker IPs:")
for ip, count in ips.most_common(5):
    print(f"  {count:>4}  {ip}")

# DETECT BRUTE FORCE ATTACKS
times_by_ip = {}
for e in logins:
    ip = e["ip"]
    t = datetime.fromisoformat(e["time"])
    if ip not in times_by_ip:
        times_by_ip[ip] = []
    times_by_ip[ip].append(t)

# CHECK FOR BRUTE FORCE
print("\nBrute-force alerts:")
for ip, times in times_by_ip.items():
    for start in times:
        count = 0
        for t in times:
            if 0 <= (t - start).total_seconds() <= WINDOW:
                count += 1
        if count >= THRESHOLD:
            print(f"  ⚠ {ip}: {count} attempts in {WINDOW}s (from {start})")
            break

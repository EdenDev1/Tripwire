import json
from collections import Counter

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

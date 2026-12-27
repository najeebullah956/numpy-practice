import numpy as np

np.random.seed(7)
# Simulated log: 200 failed logins spread over 10 IPs (IP ids 1 to 10)
ips = np.random.randint(1, 11, size=200)

# One "attacker" (IP 4) adds 150 more attempts
attacker = np.full(150, 4)


ips = np.concatenate((ips, attacker))
print(ips)

# Count failed attempts per IP
unique_ip , count = np.unique(ips, return_counts= True)

for ip, c in zip(unique_ip, count):
    print(f"IP {ip}: {c} failed login")

# Flag IPs above a threshold
threshold = 40
suspicious = unique_ip[np.where(count > threshold)]
print(f"Suspicious IPs (more than {threshold} failures): {suspicious}")

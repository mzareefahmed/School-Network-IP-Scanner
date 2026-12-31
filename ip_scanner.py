# School Network IP Scanner small project
# Made by Muhammad Zareef Ahmed - Network Assistant, Froebel International School

import os

print("School Network Scanner Started...")
print("Checking which computers are ON...")

for ip in range(1, 21):
    address = f"192.168.1.{ip}"
    response = os.system(f"ping -n 1 -w 500 {address} > nul")
    if response == 0:
        print(f"{address} - ONLINE ✅")
    else:
        print(f"{address} - OFFLINE ❌")

print("Scanning Complete!")

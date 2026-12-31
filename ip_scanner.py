# School Network IP Scanner small project
# Made by Muhammad Zareef Ahmed - Network Assistant, ABC International School
# Demo Project - For Learning Purpose

import os

print("ABC School - Lab Network Scanner Started...")
print("Checking Lab Laptops...")

# School Lab Range is 192.168.15.1 to 192.168.15.20
for ip in range(1, 21):
    address = f"192.168.15.{ip}"
    response = os.system(f"ping -n 1 -w 500 {address} > nul")
    if response == 0:
        print(f"{address} - ONLINE ✅ Laptop ON hai")
    else:
        print(f"{address} - OFFLINE ❌ Laptop OFF hai")

print("Scanning Complete!")

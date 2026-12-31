
import os
import json
import platform
import socket
from datetime import datetime

print("================================")
print(" SOC SYSTEM INFORMATION LAB")
print("================================")

consent = input("Allow basic system information collection? (Y/N): ")

if consent.upper() != "Y":
    print("Collection cancelled.")
    exit()

system_info = {
    "username": os.getlogin(),
    "hostname": socket.gethostname(),
    "operating_system": platform.system(),
    "os_version": platform.version(),
    "architecture": platform.machine(),
    "timestamp": datetime.now().isoformat()
}

os.makedirs("logs", exist_ok=True)

with open("logs/system_info.json", "w") as file:
    json.dump(system_info, file, indent=4)

print("\nInformation saved successfully!")
print("Location: logs/system_info.json")

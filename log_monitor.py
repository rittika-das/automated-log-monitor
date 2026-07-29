import time
import os
from datetime import datetime

LOG_FILE = "server_access.log"
print(">>> [DIAGNOSTIC] Python engine has started up perfectly!", flush=True)

# 1. Test log file creation
try:
    with open(LOG_FILE, 'w') as f:
        f.write("")
    print(">>> [DIAGNOSTIC] Log file created successfully inside your folder.", flush=True)
except Exception as e:
    print(f"❌ LOG FILE ERROR: {e}", flush=True)

print("\n" + "═"*60, flush=True)
print("🛡️  SOC Automation Script Activated: Monitoring System Logs...", flush=True)
print("═"*60 + "\n", flush=True)

# 2. Straightforward sequential simulation
target_hacker_ip = "192.168.1.99"
print(f"💥 [SIMULATION] Malicious actor ({target_hacker_ip}) starting automated brute-force...\n", flush=True)

for i in range(1, 6):
    time.sleep(0.5) 
    print(f"   [➔] Injecting malicious login attempt #{i}...", flush=True)
    
    # Write to log
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - IP: {target_hacker_ip} - STATUS: FAILED_LOGIN\n")
        
    # Read and confirm instantly
    print(f"📌 [MONITOR] Log Entry Captured -> IP: {target_hacker_ip} | Recent Failures: {i}/5", flush=True)

# 3. Fire the alert
print("\n" + "═"*60, flush=True)
print(f"⚠️  [ALERT] {datetime.now().strftime('%H:%M:%S')} - BRUTE FORCE ATTACK DETECTED!", flush=True)
print(f"🛑 [ACTION REQUIRED] Firewall deployed: Successfully blocked IP: {target_hacker_ip}", flush=True)
print("═"*60 + "\n", flush=True)

print(">>> [DIAGNOSTIC] Simulation completed safely. Press Ctrl+C to close.", flush=True)

# Keep window open
while True:
    time.sleep(1)

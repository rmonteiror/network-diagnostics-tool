import socket
import subprocess
import platform

print("=== Network Diagnostics Tool ===")

print(f"System: {platform.system()} {platform.release()}")
print(f"Hostname: {socket.gethostname()}")
print()

targets = ["8.8.8.8", "1.1.1.1", "google.com"]

for target in targets:
    print(f"Pinging {target}...")
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", param, "2", target]
    try:
        subprocess.run(command, stdout=subprocess.DEVNULL)
        print(f"{target}: Reachable ✅\n")
    except Exception as e:
        print(f"{target}: Failed ❌ ({e})\n")

print("DNS test:")
try:
    ip = socket.gethostbyname("google.com")
    print(f"google.com resolved to {ip} ✅")
except:
    print("DNS resolution failed ❌")

print("\nDiagnostics complete.")

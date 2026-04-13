failed_attempts = 0

with open("log.txt", "r") as file:
    logs = file.readlines()

for line in logs:
    if "Failed login attempt" in line:
        failed_attempts += 1

if failed_attempts >= 3:
    print(f"[CRITICAL] {failed_attempts} failed login attempts detected!")
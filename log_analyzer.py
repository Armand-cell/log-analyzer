# log_analyzer.py

from collections import defaultdict

# Store data
failed_attempts = 0
user_fail_count = defaultdict(int)

# Open and read log file
with open("log.txt", "r") as file:
    logs = file.readlines()

print("=== LOG ANALYSIS STARTED ===\n")

# Process each line
for line in logs:
    line = line.strip()

    # INFO logs
    if "INFO" in line:
        print(f"[INFO] {line}")

    # WARNING logs (failed login attempts)
    elif "WARNING" in line and "Failed login attempt" in line:
        print(f"[WARNING] {line}")
        failed_attempts += 1

        # Extract username
        if "user:" in line:
            user = line.split("user:")[1].strip()
            user_fail_count[user] += 1

    # ERROR logs (serious issues)
    elif "ERROR" in line:
        print(f"[HIGH ALERT] {line}")

print("\n=== SUMMARY ===")

# Total failed attempts
print(f"Total failed login attempts: {failed_attempts}")

# Brute force detection
if failed_attempts >= 3:
    print("[CRITICAL] Possible brute force attack detected!")

# Most targeted user
if user_fail_count:
    print("\nUser attack breakdown:")
    for user, count in user_fail_count.items():
        print(f" - {user}: {count} failed attempts")

    most_targeted = max(user_fail_count, key=user_fail_count.get)
    print(f"\n[ALERT] Most targeted user: {most_targeted}")

print("\n=== ANALYSIS COMPLETE ===")
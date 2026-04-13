# log_analyzer.py

with open("log.txt", "r") as file:
    logs = file.readlines()

for line in logs:
    if "Failed login attempt" in line:
        print("[Alert] suspicious activity detected:")
    print(line.strip())
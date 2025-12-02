import csv
import random

filename = "vulnerability_scan_dummy.csv"
rows_to_generate = 500

ips = [f"192.168.1.{i}" for i in range(10, 31)]

vuln_database = [
    ("SQL Injection", "Critical"),
    ("Remote Code Execution (RCE)", "Critical"),
    ("Default Password Enabled", "High"),
    ("Outdated Apache Version", "High"),
    ("Cross-Site Scripting (XSS)", "Medium"),
    ("Weak SSL Cipher", "Medium"),
    ("Information Disclosure", "Low"),
    ("Missing HttpOnly Flag", "Low")
]

statuses = ["Open", "Closed", "Open", "Open"]

print(f"Generating {rows_to_generate} rows of dummy data...")

with open(filename, mode='w', newline='') as file:
    writer = csv.writer(file)

    writer.writerow(["Host_IP", "Vulnerability_Name", "Severity", "Status"])

    for i in range(rows_to_generate):
        chosen_ip = random.choice(ips)

        vuln_name, severity = random.choice(vuln_database)

        chosen_status = random.choice(statuses)

        writer.writerow([chosen_ip, vuln_name, severity, chosen_status])

print(f"Success! File '{filename}' has been created.")
print("You can now open this file in Excel.")
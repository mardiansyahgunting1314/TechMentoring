"""Generate dummy vulnerability scan data."""

import csv
import random

IPS = [f"192.168.1.{i}" for i in range(10, 31)]

VULN_DATABASE = [
    ("SQL Injection", "Critical"),
    ("Remote Code Execution (RCE)", "Critical"),
    ("Default Password Enabled", "High"),
    ("Outdated Apache Version", "High"),
    ("Cross-Site Scripting (XSS)", "Medium"),
    ("Weak SSL Cipher", "Medium"),
    ("Information Disclosure", "Low"),
    ("Missing HttpOnly Flag", "Low")
]

STATUSES = ["Open", "Closed", "Open", "Open"]


class VulnerabilityScanGenerator:
    """Writes random vulnerability findings to a CSV file."""

    HEADERS = ["Host_IP", "Vulnerability_Name", "Severity", "Status"]

    def __init__(self, filename: str = "vulnerability_scan_dummy.csv", rows: int = 500) -> None:
        self.filename = filename
        self.rows = rows

    def create_row(self) -> list:
        chosen_ip = random.choice(IPS)
        vuln_name, severity = random.choice(VULN_DATABASE)
        chosen_status = random.choice(STATUSES)
        return [chosen_ip, vuln_name, severity, chosen_status]

    def write(self) -> None:
        with open(self.filename, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(self.HEADERS)
            for _ in range(self.rows):
                writer.writerow(self.create_row())


def main() -> int:
    generator = VulnerabilityScanGenerator()
    print(f"Generating {generator.rows} rows of dummy data...")
    generator.write()
    print(f"Success! File '{generator.filename}' has been created.")
    print("You can now open this file in Excel.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

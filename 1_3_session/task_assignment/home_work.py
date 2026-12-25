"""Membuat data tugas: Asset_Inventory.csv dan Vulnerability_Scan.csv."""

import csv
import random

ASSET_HEADERS = ['Host', 'Asset_Owner', 'Asset_Criticality']
ASSET_DATA = [
    ['srv-web-01', 'IT-Infra', 'High'],
    ['srv-db-01', 'IT-Infra', 'High'],
    ['srv-app-01', 'Dev-Team', 'Medium'],
    ['pc-finance-01', 'Finance-Team', 'Medium'],
    ['pc-ceo-01', 'Executive', 'High'],
    ['srv-files-01', 'IT-Infra', 'Medium'],
    ['pc-hr-01', 'HR-Team', 'Low'],
    ['pc-dev-01', 'Dev-Team', 'Medium'],
    ['fwl-main-01', 'IT-Security', 'High'],
    ['srv-staging-01', 'Dev-Team', 'Low']
]

SCAN_HEADERS = ['Vulnerability_Name', 'Host']
VULNERABILITIES = [
    'CVE-2021-44228 (Log4Shell)',
    'MS17-010 (EternalBlue)',
    'Outdated Apache Server v2.4.50',
    'Weak SSL/TLS Ciphers Enabled',
    'Default Admin Password (admin/admin)',
    'CVE-2023-34362 (MOVEit RCE)',
    'SQL Injection Vulnerable (login.php)'
]


class HomeworkDataGenerator:
    """Membuat daftar aset dan hasil scan kerentanan untuk tugas."""

    def __init__(self, total_findings: int = 75) -> None:
        self.total_findings = total_findings

    def build_scan_rows(self) -> list:
        known_hosts = [row[0] for row in ASSET_DATA]
        unknown_hosts = ['unknown-device-123', 'pc-guest-05']
        host_pool = (known_hosts * 7) + unknown_hosts

        rows = []
        for _ in range(self.total_findings):
            vuln = random.choice(VULNERABILITIES)
            host = random.choice(host_pool)

            if random.random() < 0.3:
                host = random.choice(['srv-web-01', 'srv-db-01', 'pc-ceo-01'])

            rows.append([vuln, host])

        random.shuffle(rows)
        return rows

    def write_csv(self, filename: str, headers: list, rows: list) -> None:
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            writer.writerows(rows)


def main() -> int:
    generator = HomeworkDataGenerator()
    status = 0
    try:
        generator.write_csv('Asset_Inventory.csv', ASSET_HEADERS, ASSET_DATA)
        print("File 'Asset_Inventory.csv' berhasil dibuat di lokasi ini.")
    except IOError as e:
        print(f"GAGAL membuat 'Asset_Inventory.csv': {e}")
        status = 1

    rows = generator.build_scan_rows()
    try:
        generator.write_csv('Vulnerability_Scan.csv', SCAN_HEADERS, rows)
        print("File 'Vulnerability_Scan.csv' (75 temuan) berhasil dibuat di lokasi ini.")
    except IOError as e:
        print(f"GAGAL membuat 'Vulnerability_Scan.csv': {e}")
        status = 1

    print("Semua file tugas untuk Sesi 1.3 sudah siap!")
    return status


if __name__ == "__main__":
    raise SystemExit(main())

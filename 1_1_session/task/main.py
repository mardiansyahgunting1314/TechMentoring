"""Membuat data latihan: Asset_Inventory.csv dan Vulnerability_Scan.csv."""

import csv
import random

# Tabel acuan (master list). "Unique Key" kita adalah Host.
ASSET_HEADERS = ['Host', 'Asset_Owner', 'Asset_Criticality']
ASSET_DATA = [
    ['srv-web-01', 'IT-Infra', 'High'],
    ['srv-db-01', 'IT-Infra', 'High'],
    ['srv-app-01', 'Dev-Team', 'Medium'],
    ['srv-files-01', 'IT-Infra', 'Medium'],
    ['pc-sales-01', 'Sales-Team', 'Low'],
    ['pc-dev-01', 'Dev-Team', 'Medium'],
    ['pc-hr-01', 'HR-Team', 'Low'],
    ['srv-dc-01', 'IT-Infra', 'High'],
    ['fwl-main-01', 'IT-Security', 'High'],
    ['pc-finance-01', 'Finance-Team', 'Medium']
]

# Data mentah hasil scan.
SCAN_HEADERS = ['Nama_Kerentanan', 'Host']

# Daftar kerentanan yang mungkin ditemukan
VULNERABILITIES = [
    'CVE-2021-44228 (Log4Shell)',
    'CVE-2023-34362 (MOVEit RCE)',
    'MS-21-001 (Exchange RCE)',
    'Outdated OpenSSL 1.1.1',
    'Weak SSH Ciphers Enabled',
    'SQL Injection Vulnerable',
    'Default Admin Credentials'
]


class TaskDataGenerator:
    """Membuat daftar aset dan hasil scan kerentanan palsu."""

    def __init__(self, total_findings: int = 50) -> None:
        self.total_findings = total_findings

    def build_scan_rows(self) -> list:
        known_hosts = [row[0] for row in ASSET_DATA]
        # Kita sengaja membuat beberapa host memiliki BANYAK kerentanan
        hosts_to_scan = (known_hosts * 3) + ['srv-web-02', 'pc-guest-01']  # 2 host 'tidak dikenal'
        random.shuffle(hosts_to_scan)

        rows = []
        for _ in range(self.total_findings):
            host = random.choice(hosts_to_scan)
            vuln = random.choice(VULNERABILITIES)

            # Pastikan srv-web-01 (High Criticality) punya banyak masalah
            if random.random() < 0.2:  # 20% kemungkinan
                host = 'srv-web-01'

            rows.append([vuln, host])

        # Urutkan berdasarkan host agar lebih mudah dilihat
        rows.sort(key=lambda x: x[1])
        return rows

    def write_csv(self, filename: str, headers: list, rows: list) -> None:
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            writer.writerows(rows)


def main() -> int:
    generator = TaskDataGenerator()
    status = 0
    try:
        generator.write_csv('Asset_Inventory.csv', ASSET_HEADERS, ASSET_DATA)
        print("✅ File 'Asset_Inventory.csv' (master list) berhasil dibuat.")
    except IOError as e:
        print(f"❌ GAGAL membuat 'Asset_Inventory.csv': {e}")
        status = 1

    rows = generator.build_scan_rows()
    try:
        generator.write_csv('Vulnerability_Scan.csv', SCAN_HEADERS, rows)
        print("✅ File 'Vulnerability_Scan.csv' (50 temuan) berhasil dibuat.")
    except IOError as e:
        print(f"❌ GAGAL membuat 'Vulnerability_Scan.csv': {e}")
        status = 1

    print("\n🎉 Semua file untuk TUGAS Sesi 1.3 sudah siap!")
    return status


if __name__ == "__main__":
    raise SystemExit(main())

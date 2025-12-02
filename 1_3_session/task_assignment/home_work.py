import csv
import random

asset_headers = ['Host', 'Asset_Owner', 'Asset_Criticality']
asset_data = [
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

known_hosts = [row[0] for row in asset_data]

nama_file_asset = 'Asset_Inventory.csv'

try:
    with open(nama_file_asset, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(asset_headers)
        writer.writerows(asset_data)
    print(f"File 'Asset_Inventory.csv' berhasil dibuat di lokasi ini.")
except IOError as e:
    print(f"GAGAL membuat 'Asset_Inventory.csv': {e}")


scan_headers = ['Vulnerability_Name', 'Host']
vulnerabilities = [
    'CVE-2021-44228 (Log4Shell)',
    'MS17-010 (EternalBlue)',
    'Outdated Apache Server v2.4.50',
    'Weak SSL/TLS Ciphers Enabled',
    'Default Admin Password (admin/admin)',
    'CVE-2023-34362 (MOVEit RCE)',
    'SQL Injection Vulnerable (login.php)'
]

unknown_hosts = ['unknown-device-123', 'pc-guest-05']
host_pool = (known_hosts * 7) + unknown_hosts

scan_data = []
for _ in range(75):
    vuln = random.choice(vulnerabilities)
    host = random.choice(host_pool)

    if random.random() < 0.3:
        host = random.choice(['srv-web-01', 'srv-db-01', 'pc-ceo-01'])

    scan_data.append([vuln, host])

random.shuffle(scan_data)

nama_file_scan = 'Vulnerability_Scan.csv'

try:
    with open(nama_file_scan, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(scan_headers)
        writer.writerows(scan_data)
    print(f"File 'Vulnerability_Scan.csv' (75 temuan) berhasil dibuat di lokasi ini.")
except IOError as e:
    print(f"GAGAL membuat 'Vulnerability_Scan.csv': {e}")

print(f"Semua file tugas untuk Sesi 1.3 sudah siap!")
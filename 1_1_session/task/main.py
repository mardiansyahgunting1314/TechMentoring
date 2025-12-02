import csv
import random

# --- Bagian 1: Membuat 'Asset_Inventory.csv' ---
# Ini adalah tabel acuan (master list) kita.
# Kolomnya: Host, Pemilik_Aset, Level_Kritis_Aset
# Ini adalah "Unique Key" kita -> Host

asset_headers = ['Host', 'Asset_Owner', 'Asset_Criticality']
asset_data = [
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

# Ambil daftar host yang 'sah' dari data aset
known_hosts = [row[0] for row in asset_data]

# Menulis file 'Asset_Inventory.csv'
try:
    with open('Asset_Inventory.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(asset_headers)
        writer.writerows(asset_data)
    print("✅ File 'Asset_Inventory.csv' (master list) berhasil dibuat.")

except IOError as e:
    print(f"❌ GAGAL membuat 'Asset_Inventory.csv': {e}")

# --- Bagian 2: Membuat 'Vulnerability_Scan.csv' ---
# Ini adalah data mentah hasil scan kita.
# Kolomnya: Nama_Kerentanan, Host

scan_headers = ['Nama_Kerentanan', 'Host']
scan_data = []

# Daftar kerentanan yang mungkin ditemukan
vulnerabilities = [
    'CVE-2021-44228 (Log4Shell)',
    'CVE-2023-34362 (MOVEit RCE)',
    'MS-21-001 (Exchange RCE)',
    'Outdated OpenSSL 1.1.1',
    'Weak SSH Ciphers Enabled',
    'SQL Injection Vulnerable',
    'Default Admin Credentials'
]

# Buat data scan palsu
# Kita akan sengaja membuat beberapa host memiliki BANYAK kerentanan
hosts_to_scan = (known_hosts * 3) + ['srv-web-02', 'pc-guest-01']  # Menambah 2 host 'tidak dikenal'
random.shuffle(hosts_to_scan)

# Hasilkan 50 temuan kerentanan
for _ in range(50):
    host = random.choice(hosts_to_scan)
    vuln = random.choice(vulnerabilities)

    # Pastikan srv-web-01 (High Criticality) punya banyak masalah
    if random.random() < 0.2:  # 20% kemungkinan
        host = 'srv-web-01'

    scan_data.append([vuln, host])

# Urutkan berdasarkan host agar lebih mudah dilihat
scan_data.sort(key=lambda x: x[1])

# Menulis file 'Vulnerability_Scan.csv'
try:
    with open('Vulnerability_Scan.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(scan_headers)
        writer.writerows(scan_data)
    print("✅ File 'Vulnerability_Scan.csv' (50 temuan) berhasil dibuat.")

except IOError as e:
    print(f"❌ GAGAL membuat 'Vulnerability_Scan.csv': {e}")

print("\n🎉 Semua file untuk TUGAS Sesi 1.3 sudah siap!")
import csv
import random
from datetime import datetime, timedelta

blacklist_headers = ['IP_Address', 'Attacker_Info']
blacklist_data = [
    ['1.2.3.4', 'Known Bad Actor (RU)'],
    ['104.21.23.15', 'Botnet C&C'],
    ['198.51.100.10', 'Phishing Host'],
    ['203.0.113.5', 'Tor Exit Node'],
    ['185.15.59.223', 'Scanning IP'],
    ['8.8.8.8', 'Google DNS (Safe)']
]

try:
    with open('IP_Blacklist.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(blacklist_headers)
        writer.writerows(blacklist_data)
    print("✅ File 'IP_Blacklist.csv' (tabel acuan) berhasil dibuat.")

except IOError as e:
    print(f"❌ GAGAL membuat 'IP_Blacklist.csv': {e}")

log_headers = ['Timestamp', 'Action', 'Source_IP', 'Destination_Port']
log_data = []

signal_ips = [row[0] for row in blacklist_data]
safe_ip = '8.8.8.8'

ports = ['443', '80', '22', '3389', '53', '8080']

def get_random_timestamp():
    end_time = datetime.now()
    start_time = end_time - timedelta(hours=1)
    random_time = start_time + (end_time - start_time) * random.random()
    return random_time.strftime('%Y-%m-%d %H:%M:%S')


for _ in range(200):
    timestamp = get_random_timestamp()


    ip_choice = random.choice(signal_ips)

    if ip_choice == safe_ip:
        action = 'ALLOW'
        port = '53'
    else:
        action = 'DENY'
        port = random.choice(['22', '80', '443', '3389'])

    log_data.append([timestamp, action, ip_choice, port])

random.shuffle(log_data)

try:
    with open('Firewall_Log.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(log_headers)
        writer.writerows(log_data)
    print("✅ File 'Firewall_Log.csv' (200 baris) berhasil dibuat. (100% Match)")

except IOError as e:
    print(f"❌ GAGAL membuat 'Firewall_Log.csv': {e}")

print("\n🎉 File demo (100% terhubung) sudah siap!")
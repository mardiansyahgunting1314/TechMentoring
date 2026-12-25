"""Membuat data demo: IP_Blacklist.csv dan Firewall_Log.csv."""

import csv
import random
from datetime import datetime, timedelta

BLACKLIST_HEADERS = ['IP_Address', 'Attacker_Info']
BLACKLIST_DATA = [
    ['1.2.3.4', 'Known Bad Actor (RU)'],
    ['104.21.23.15', 'Botnet C&C'],
    ['198.51.100.10', 'Phishing Host'],
    ['203.0.113.5', 'Tor Exit Node'],
    ['185.15.59.223', 'Scanning IP'],
    ['8.8.8.8', 'Google DNS (Safe)']
]

LOG_HEADERS = ['Timestamp', 'Action', 'Source_IP', 'Destination_Port']
SAFE_IP = '8.8.8.8'


class FirewallDemoGenerator:
    """Membuat log firewall yang semua IP-nya ada di tabel acuan."""

    def __init__(self, total_logs: int = 200) -> None:
        self.total_logs = total_logs

    def random_timestamp(self) -> str:
        end_time = datetime.now()
        start_time = end_time - timedelta(hours=1)
        random_time = start_time + (end_time - start_time) * random.random()
        return random_time.strftime('%Y-%m-%d %H:%M:%S')

    def build_log_rows(self) -> list:
        signal_ips = [row[0] for row in BLACKLIST_DATA]

        rows = []
        for _ in range(self.total_logs):
            timestamp = self.random_timestamp()
            ip_choice = random.choice(signal_ips)

            if ip_choice == SAFE_IP:
                action = 'ALLOW'
                port = '53'
            else:
                action = 'DENY'
                port = random.choice(['22', '80', '443', '3389'])

            rows.append([timestamp, action, ip_choice, port])

        random.shuffle(rows)
        return rows

    def write_csv(self, filename: str, headers: list, rows: list) -> None:
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            writer.writerows(rows)


def main() -> int:
    generator = FirewallDemoGenerator()
    status = 0
    try:
        generator.write_csv('IP_Blacklist.csv', BLACKLIST_HEADERS, BLACKLIST_DATA)
        print("✅ File 'IP_Blacklist.csv' (tabel acuan) berhasil dibuat.")
    except IOError as e:
        print(f"❌ GAGAL membuat 'IP_Blacklist.csv': {e}")
        status = 1

    rows = generator.build_log_rows()
    try:
        generator.write_csv('Firewall_Log.csv', LOG_HEADERS, rows)
        print("✅ File 'Firewall_Log.csv' (200 baris) berhasil dibuat. (100% Match)")
    except IOError as e:
        print(f"❌ GAGAL membuat 'Firewall_Log.csv': {e}")
        status = 1

    print("\n🎉 File demo (100% terhubung) sudah siap!")
    return status


if __name__ == "__main__":
    raise SystemExit(main())

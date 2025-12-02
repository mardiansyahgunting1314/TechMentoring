import pandas as pd
import random
from datetime import datetime, timedelta

jumlah_data = 10000

daftar_source_ip = [
    "192.168.1.10", "192.168.1.15", "10.0.0.5", "172.16.0.23",
    "203.0.113.45", "198.51.100.12", "192.168.1.100", "10.0.0.99",
    "45.33.22.11", "104.20.11.5", "172.16.0.50", "192.168.1.200"
]

actions = ["ALLOW", "DENY"]
protocols = ["TCP", "UDP", "ICMP"]


def generate_random_ip():
    return f"{random.randint(1, 255)}.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(0, 255)}"

data_logs = []
waktu_awal = datetime(2025, 11, 22, 8, 0, 0)  # Mulai dari jam 8 pagi

print("Sedang membuat 10.000 baris data... Mohon tunggu sebentar.")

for i in range(jumlah_data):
    waktu_log = waktu_awal + timedelta(seconds=i * random.randint(1, 5))

    src_ip = random.choice(daftar_source_ip)
    dest_ip = generate_random_ip()
    proto = random.choice(protocols)

    act = random.choices(actions, weights=[80, 20], k=1)[0]

    data_logs.append({
        "Timestamp": waktu_log,
        "Source_IP": src_ip,
        "Destination_IP": dest_ip,
        "Protocol": proto,
        "Action": act
    })

df_firewall = pd.DataFrame(data_logs)
nama_file = "firewall_logs_10k.csv"
df_firewall.to_csv(nama_file, index=False)

print(f"Selesai! File '{nama_file}' berisi {jumlah_data} baris siap dianalisis.")
import pandas as pd
import random
from datetime import datetime, timedelta


NUM_NORMAL_LOGS = 130
NUM_NOISY_ANOMALY = 40
NUM_DISTRACTOR_ANOMALY = 10

# --- Konfigurasi "Noise" (Data Normal) ---
normal_users = ['b.kurniawan', 's.rahayu', 'd.wijaya', 'r.lim', 'a.lee']
normal_ips = [
    '192.168.1.15', '192.168.1.20', '192.168.1.35', '192.168.2.22',
    '10.1.1.50', '10.1.1.58'
]
normal_status = ['Access Granted', 'File_Read', 'Logout', 'File_Write']


noisy_ip = '10.254.254.10'
anomaly_status = 'Access Denied'

log_data = []

current_time = datetime(2025, 11, 8, 13, 0, 0)
time_window_seconds = 3 * 60 * 60

for i in range(NUM_NORMAL_LOGS):
    user = random.choice(normal_users)
    ip = random.choice(normal_ips)
    status = random.choice(normal_status)
    desc = f'Action {status} by user {user}'
    time_offset = timedelta(seconds=random.randint(1, time_window_seconds))
    log_data.append([
        (current_time + time_offset).isoformat(),
        ip,
        user,
        status,
        desc
    ])

for i in range(NUM_NOISY_ANOMALY):
    user = 'unknown'
    ip = noisy_ip
    status = anomaly_status
    desc = f'Failed access attempt to resource /admin'
    time_offset = timedelta(seconds=random.randint(1, time_window_seconds))
    log_data.append([
        (current_time + time_offset).isoformat(),
        ip,
        user,
        status,
        desc
    ])

for i in range(NUM_DISTRACTOR_ANOMALY):
    user = random.choice(normal_users)
    ip = random.choice(normal_ips)
    status = anomaly_status
    desc = f'Failed access attempt to resource /files'
    time_offset = timedelta(seconds=random.randint(1, time_window_seconds))
    log_data.append([
        (current_time + time_offset).isoformat(),
        ip,
        user,
        status,
        desc
    ])

columns = ['Timestamp', 'IP_Address', 'Username', 'Status', 'Event_Description']
df = pd.DataFrame(log_data, columns=columns)

df = df.sort_values(by='Timestamp').reset_index(drop=True)

file_name = 'log_practice_1.2.csv'
df.to_csv(file_name, index=False)

print(f"File '{file_name}' berhasil dibuat dengan {len(df)} baris data.")
print(f"IP 'berisik' yang harus ditemukan: {noisy_ip} (muncul {NUM_NOISY_ANOMALY} kali)")
print(df.head())
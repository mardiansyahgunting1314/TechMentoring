import pandas as pd
import random
from datetime import datetime, timedelta

NUM_NORMAL_LOGS = 9900
NUM_ANOMALY_SIGNAL = 70
NUM_ANOMALY_DISTRACTOR = 30

normal_users = ['jdoe', 'asmith', 'b.kurniawan', 's.rahayu', 'd.wijaya', 'r.lim', 'a.lee', 'm.chen', 'k.sato', 'p.patel']
normal_ips = [
    '192.168.1.10', '192.168.1.25', '192.168.1.30', '192.168.2.15',
    '10.1.1.50', '10.1.1.55', '10.1.1.80', '10.1.2.100', '172.16.0.5', '172.16.0.10'
]
normal_status = 'Login Successful'

attacker_user = 'attacker_01'
attacker_ip = '198.51.100.12'
attacker_status = 'Login Failed'

log_data = []

current_time = datetime(2025, 11, 8, 0, 0, 0)
full_day_seconds = 24 * 60 * 60

for i in range(NUM_NORMAL_LOGS):
    user = random.choice(normal_users)
    ip = random.choice(normal_ips)
    status = normal_status
    desc = f'User {user} login from {ip}'
    time_offset = timedelta(seconds=random.randint(1, full_day_seconds))
    log_data.append([
        (current_time + time_offset).isoformat(),
        ip,
        user,
        status,
        desc
    ])

for i in range(NUM_ANOMALY_SIGNAL):
    user = attacker_user
    ip = attacker_ip
    status = attacker_status
    desc = f'Failed login attempt for user {user} from {ip}'
    attack_start_time = 10 * 60 * 60
    time_offset = timedelta(seconds=random.randint(attack_start_time, attack_start_time + 600))
    log_data.append([
        (current_time + time_offset).isoformat(),
        ip,
        user,
        status,
        desc
    ])

for i in range(NUM_ANOMALY_DISTRACTOR):
    user = random.choice(normal_users)
    ip = random.choice(normal_ips)
    status = attacker_status
    desc = f'Failed login attempt for user {user} from {ip}'
    time_offset = timedelta(seconds=random.randint(1, full_day_seconds))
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

file_name = 'dummy_log.csv'
df.to_csv(file_name, index=False)

print(f"File '{file_name}' berhasil dibuat dengan {len(df)} baris data.")
print(df.head())
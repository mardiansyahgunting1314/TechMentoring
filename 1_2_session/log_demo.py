"""Membuat log login dummy dengan pola serangan brute force."""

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

COLUMNS = ['Timestamp', 'IP_Address', 'Username', 'Status', 'Event_Description']


class DemoLogGenerator:
    """Membuat log normal, serangan, dan pengecoh."""

    def __init__(self, start_time: datetime = datetime(2025, 11, 8, 0, 0, 0)) -> None:
        self.start_time = start_time

    def _row(self, offset_seconds: int, ip: str, user: str, status: str, desc: str) -> list:
        timestamp = (self.start_time + timedelta(seconds=offset_seconds)).isoformat()
        return [timestamp, ip, user, status, desc]

    def build(self) -> pd.DataFrame:
        log_data = []
        full_day_seconds = 24 * 60 * 60

        for _ in range(NUM_NORMAL_LOGS):
            user = random.choice(normal_users)
            ip = random.choice(normal_ips)
            desc = f'User {user} login from {ip}'
            offset = random.randint(1, full_day_seconds)
            log_data.append(self._row(offset, ip, user, normal_status, desc))

        attack_start_time = 10 * 60 * 60
        for _ in range(NUM_ANOMALY_SIGNAL):
            desc = f'Failed login attempt for user {attacker_user} from {attacker_ip}'
            offset = random.randint(attack_start_time, attack_start_time + 600)
            log_data.append(self._row(offset, attacker_ip, attacker_user, attacker_status, desc))

        for _ in range(NUM_ANOMALY_DISTRACTOR):
            user = random.choice(normal_users)
            ip = random.choice(normal_ips)
            desc = f'Failed login attempt for user {user} from {ip}'
            offset = random.randint(1, full_day_seconds)
            log_data.append(self._row(offset, ip, user, attacker_status, desc))

        df = pd.DataFrame(log_data, columns=COLUMNS)
        return df.sort_values(by='Timestamp').reset_index(drop=True)


def main() -> int:
    df = DemoLogGenerator().build()
    file_name = 'dummy_log.csv'
    df.to_csv(file_name, index=False)

    print(f"File '{file_name}' berhasil dibuat dengan {len(df)} baris data.")
    print(df.head())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

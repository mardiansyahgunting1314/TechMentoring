"""Membuat log latihan dengan satu IP 'berisik' yang harus ditemukan."""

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

COLUMNS = ['Timestamp', 'IP_Address', 'Username', 'Status', 'Event_Description']


class PracticeLogGenerator:
    """Membuat log normal, anomali berisik, dan pengecoh."""

    def __init__(
        self,
        start_time: datetime = datetime(2025, 11, 8, 13, 0, 0),
        window_seconds: int = 3 * 60 * 60,
    ) -> None:
        self.start_time = start_time
        self.window_seconds = window_seconds

    def _row(self, ip: str, user: str, status: str, desc: str) -> list:
        offset = timedelta(seconds=random.randint(1, self.window_seconds))
        return [(self.start_time + offset).isoformat(), ip, user, status, desc]

    def build(self) -> pd.DataFrame:
        log_data = []

        for _ in range(NUM_NORMAL_LOGS):
            user = random.choice(normal_users)
            ip = random.choice(normal_ips)
            status = random.choice(normal_status)
            log_data.append(self._row(ip, user, status, f'Action {status} by user {user}'))

        for _ in range(NUM_NOISY_ANOMALY):
            desc = 'Failed access attempt to resource /admin'
            log_data.append(self._row(noisy_ip, 'unknown', anomaly_status, desc))

        for _ in range(NUM_DISTRACTOR_ANOMALY):
            user = random.choice(normal_users)
            ip = random.choice(normal_ips)
            desc = 'Failed access attempt to resource /files'
            log_data.append(self._row(ip, user, anomaly_status, desc))

        df = pd.DataFrame(log_data, columns=COLUMNS)
        return df.sort_values(by='Timestamp').reset_index(drop=True)


def main() -> int:
    df = PracticeLogGenerator().build()
    file_name = 'log_practice_1.2.csv'
    df.to_csv(file_name, index=False)

    print(f"File '{file_name}' berhasil dibuat dengan {len(df)} baris data.")
    print(f"IP 'berisik' yang harus ditemukan: {noisy_ip} (muncul {NUM_NOISY_ANOMALY} kali)")
    print(df.head())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Membuat data log firewall acak (firewall_logs_10k.csv)."""

import pandas as pd
import random
from datetime import datetime, timedelta

daftar_source_ip = [
    "192.168.1.10", "192.168.1.15", "10.0.0.5", "172.16.0.23",
    "203.0.113.45", "198.51.100.12", "192.168.1.100", "10.0.0.99",
    "45.33.22.11", "104.20.11.5", "172.16.0.50", "192.168.1.200"
]

actions = ["ALLOW", "DENY"]
protocols = ["TCP", "UDP", "ICMP"]


class FirewallLogGenerator:
    """Membuat baris log firewall acak."""

    def __init__(
        self,
        total_rows: int = 10000,
        start_time: datetime = datetime(2025, 11, 22, 8, 0, 0),  # Mulai dari jam 8 pagi
    ) -> None:
        self.total_rows = total_rows
        self.start_time = start_time

    @staticmethod
    def random_ip() -> str:
        return f"{random.randint(1, 255)}.{random.randint(0, 255)}.{random.randint(0, 255)}.{random.randint(0, 255)}"

    def create_row(self, index: int) -> dict:
        log_time = self.start_time + timedelta(seconds=index * random.randint(1, 5))

        src_ip = random.choice(daftar_source_ip)
        dest_ip = self.random_ip()
        proto = random.choice(protocols)
        act = random.choices(actions, weights=[80, 20], k=1)[0]

        return {
            "Timestamp": log_time,
            "Source_IP": src_ip,
            "Destination_IP": dest_ip,
            "Protocol": proto,
            "Action": act
        }

    def build(self) -> pd.DataFrame:
        return pd.DataFrame([self.create_row(i) for i in range(self.total_rows)])


def main() -> int:
    generator = FirewallLogGenerator()
    print("Sedang membuat 10.000 baris data... Mohon tunggu sebentar.")
    nama_file = "firewall_logs_10k.csv"
    generator.build().to_csv(nama_file, index=False)
    print(f"Selesai! File '{nama_file}' berisi {generator.total_rows} baris siap dianalisis.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

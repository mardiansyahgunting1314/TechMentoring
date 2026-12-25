"""Membuat file log keamanan acak (security_logs.csv)."""

import random
import datetime
import csv

LOG_LEVELS = ["INFO", "WARNING", "ERROR", "CRITICAL", "DEBUG"]

# Hanya 6 alamat IP unik
IP_POOL = [
    "192.168.1.10",
    "10.0.0.5",
    "172.16.0.22",
    "8.8.8.8",
    "203.0.113.45",
    "198.51.100.12"
]

MESSAGES = [
    "GET /api/v1/users HTTP/1.1",
    "POST /login.php HTTP/1.1",
    "GET /static/image.jpg HTTP/1.1",
    "Failed login attempt for user 'admin'",
    "Unauthorized access attempt detected",
    "Database connection successful",
    "Null pointer exception at user_processor.py",
    "System scan initiated",
    "User 'jane.doe' accessed /admin/dashboard",
    "Payment processed successfully",
    "Service 'auth_service' restarting"
]

OUTPUT_FILE_NAME = "security_logs.csv"
TOTAL_LINES = 500
HEADERS = ["Timestamp", "Level", "IP_Address", "Message"]


class SecurityLogGenerator:
    """Menulis baris log acak ke satu file CSV."""

    def __init__(self, output_file: str = OUTPUT_FILE_NAME, total_lines: int = TOTAL_LINES) -> None:
        self.output_file = output_file
        self.total_lines = total_lines

    def create_row(self) -> list:
        base_time = datetime.datetime(2025, 11, 8, 15, 0, 0)
        random_seconds = random.randint(0, 86400)
        timestamp = (base_time - datetime.timedelta(seconds=random_seconds)).strftime('%Y-%m-%d %H:%M:%S')

        level = random.choice(LOG_LEVELS)
        ip = random.choice(IP_POOL)
        message = random.choice(MESSAGES)

        return [timestamp, level, ip, message]

    def write(self) -> None:
        with open(self.output_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)
            for _ in range(self.total_lines):
                writer.writerow(self.create_row())


def main() -> int:
    print("Memulai pembuatan file log CSV...")
    generator = SecurityLogGenerator()
    try:
        generator.write()
    except Exception as e:
        print(f"Terjadi error: {e}")
        return 1
    print(f"\nBerhasil! {generator.total_lines} baris log telah dibuat.")
    print(f"Data disimpan dalam satu file: {generator.output_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

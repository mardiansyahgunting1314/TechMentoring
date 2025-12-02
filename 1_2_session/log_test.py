import random
import datetime
import csv

print("Memulai pembuatan file log CSV...")

LOG_LEVELS = ["INFO", "WARNING", "ERROR", "CRITICAL", "DEBUG"]

# --- PERUBAHAN DI SINI ---
# IP_POOL sekarang hanya berisi 6 alamat IP unik
IP_POOL = [
    "192.168.1.10",
    "10.0.0.5",
    "172.16.0.22",
    "8.8.8.8",
    "203.0.113.45",
    "198.51.100.12"
]
# Loop 'for _ in range(50)' telah dihapus.
# --- AKHIR PERUBAHAN ---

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


def create_log_data():
    base_time = datetime.datetime(2025, 11, 8, 15, 0, 0)
    random_seconds = random.randint(0, 86400)
    timestamp = (base_time - datetime.timedelta(seconds=random_seconds)).strftime('%Y-%m-%d %H:%M:%S')

    level = random.choice(LOG_LEVELS)

    ip = random.choice(IP_POOL)

    message = random.choice(MESSAGES)

    return [timestamp, level, ip, message]


try:
    with open(OUTPUT_FILE_NAME, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)

        writer.writerow(HEADERS)

        for i in range(TOTAL_LINES):
            log_data_list = create_log_data()
            writer.writerow(log_data_list)

    print(f"\nBerhasil! {TOTAL_LINES} baris log telah dibuat.")
    print(f"Data disimpan dalam satu file: {OUTPUT_FILE_NAME}")

except Exception as e:
    print(f"Terjadi error: {e}")
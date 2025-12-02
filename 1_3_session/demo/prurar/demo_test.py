import csv
import random
from datetime import datetime, timedelta

karyawan_headers = [
    'Employee_ID', 'Username', 'Full_Name', 'Department', 'Job_Title',
    'Manager_Username', 'Office_Location', 'Email', 'Phone_Extension',
    'Access_Level', 'Last_Password_Change', 'Status', 'Hire_Date'
]

karyawan_data = [
    ['1001', 'jsmith', 'John Smith', 'IT Security', 'Security Analyst', 'rlee', 'New York', 'jsmith@company.com', 'x4501', 'Admin', '2025-10-15', 'Active', '2020-05-10'],
    ['1002', 'awong', 'Alice Wong', 'Engineering', 'Software Engineer II', 'badebayo', 'San Francisco', 'awong@company.com', 'x2304', 'User', '2025-09-30', 'Active', '2021-03-12'],
    ['1003', 'mchen', 'Michael Chen', 'Sales', 'Account Executive', 'dperez', 'New York', 'mchen@company.com', 'x4502', 'User', '2025-10-22', 'Active', '2019-11-01'],
    ['1004', 'badebayo', 'Bayo Adebayo', 'Engineering', 'Engineering Manager', 'awong', 'San Francisco', 'badebayo@company.com', 'x2301', 'Manager', '2025-08-10', 'Active', '2018-07-20'],
    ['1005', 'sgupta', 'Sunita Gupta', 'Finance', 'Financial Analyst', 'tbrown', 'London', 'sgupta@company.com', 'x7801', 'User', '2025-11-01', 'Active', '2022-01-15'],
    ['1006', 'rlee', 'Robert Lee', 'IT Security', 'Security Manager', 'jsmith', 'New York', 'rlee@company.com', 'x4500', 'Manager', '2025-09-15', 'Active', '2017-02-28'],
    ['1007', 'dperez', 'Diana Perez', 'Sales', 'Sales Director', 'mchen', 'New York', 'dperez@company.com', 'x4509', 'Manager', '2025-10-05', 'Active', '2016-08-19'],
    ['1008', 'kjohnson', 'Kevin Johnson', 'Marketing', 'Marketing Specialist', 'kjohnson', 'San Francisco', 'kjohnson@company.com', 'x2310', 'User', '2025-10-11', 'On_Leave', '2021-06-05'],
    ['1009', 'tbrown', 'Tamika Brown', 'Finance', 'Finance Manager', 'sgupta', 'London', 'tbrown@company.com', 'x7800', 'Manager', '2025-09-28', 'Active', '2019-04-30'],
    ['1010', 'lgarcia', 'Luis Garcia', 'IT Security', 'Incident Responder', 'rlee', 'New York', 'lgarcia@company.com', 'x4503', 'Admin', '2025-10-18', 'Active', '2023-01-20']
]

try:
    with open('01 Data Karyawan.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(karyawan_headers)
        writer.writerows(karyawan_data)
    print("File '01 Data Karyawan.csv' (13 kolom) berhasil dibuat.")

except IOError as e:
    print(f"GAGAL membuat '01 Data Karyawan.csv': {e}")


log_headers = ['Timestamp', 'Username']
log_data = []

known_users = [row[1] for row in karyawan_data]

unknown_users = ['admin', 'guest', 'support', 'root', 'service_acct', 'scanner', 'backup_user', 'temp_user']

possible_logins = (known_users * 80) + (unknown_users * 4)

def get_random_timestamp():
    end_time = datetime.now()
    start_time = end_time - timedelta(days=7)
    random_time = start_time + (end_time - start_time) * random.random()
    return random_time.strftime('%Y-%m-%d %H:%M:%S')

for _ in range(1000):
    timestamp = get_random_timestamp()
    username = random.choice(possible_logins)
    log_data.append([timestamp, username])

log_data.sort(key=lambda x: x[0])

try:
    with open('02 Log login.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(log_headers)
        writer.writerows(log_data)
    print("File '02 Log login.csv' (1000 baris) berhasil dibuat.")

except IOError as e:
    print(f"GAGAL membuat '02 Log login.csv': {e}")

print("\n🎉 Semua file untuk Sesi 1.3 (Praktek) dengan nama baru sudah siap!")
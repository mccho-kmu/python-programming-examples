filename = "drive_log_2025.txt"
try:
    with open(filename, encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print(f"'{filename}' 파일이 없습니다. 새로 시작합니다.")

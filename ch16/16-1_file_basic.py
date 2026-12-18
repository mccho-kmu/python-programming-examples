# 1) 쓰기
with open("drive_log.txt", "w", encoding="utf-8") as f:
    f.write("월 12.5\n")
    f.write("화 30.2\n")
    f.write("수 8.7\n")
print("기록 저장 완료")

# 2) 추가
with open("drive_log.txt", "a", encoding="utf-8") as f:
    f.write("목 45.0\n")

# 3) 한 줄씩 읽기
total = 0.0
with open("drive_log.txt", "r", encoding="utf-8") as f:
    for line in f:                      # 파일도 for로 한 줄씩 읽을 수 있다
        day, km = line.strip().split()  # 줄바꿈 제거 후 나누기
        total += float(km)
        print(f"{day}요일: {km} km")
print(f"총 주행 거리: {total:.1f} km")

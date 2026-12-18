with open("log.txt", encoding="utf-8") as f:   # 모드를 생략하면 "r"(읽기)
    whole = f.read()                            # ① 전체를 문자열 하나로
print(repr(whole))

with open("log.txt", encoding="utf-8") as f:
    first = f.readline()                        # ② 한 줄만
    second = f.readline()                       #    (다음 줄)
print(repr(first))
print(repr(second.strip()))                     # strip()으로 줄바꿈 제거

with open("log.txt", encoding="utf-8") as f:
    lines = f.readlines()                       # ③ 모든 줄을 리스트로
print(len(lines), "줄")
for line in lines:
    parts = line.split()
    print(parts[0], parts[-1], "km")            # 날짜와 마지막 칸(거리)

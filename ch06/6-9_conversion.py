print(int("120") + 30)          # 문자열 → 정수: 150
print(float("3.5") * 2)         # 문자열 → 실수: 7.0
print(int(3.99))                # 실수 → 정수: 소수점 아래 버림 → 3
print(round(3.5), round(4.5))   # 반올림: 짝수 쪽으로 → 4 4
print(str(2026) + "년")         # 정수 → 문자열: 이어 붙이기 가능
print("10" + "20")              # 문자열끼리 + 는 이어 붙이기 → 1020
print(bool(0), bool(5), bool(""), bool("hi"))

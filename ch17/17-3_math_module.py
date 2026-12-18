import math

minutes = 75
units = math.ceil((minutes - 30) / 10)  # 10분 단위 올림 (45분 → 5단위)
print("추가 단위:", units)
print(math.floor(7.9), math.ceil(7.1), round(7.5), int(7.9))
print(math.sqrt(3 ** 2 + 4 ** 2), math.hypot(3, 4))
print(round(math.pi, 4), round(math.radians(180), 4))
print(math.isclose(0.1 + 0.2, 0.3))      # 실수를 '충분히 가까운지'로 비교

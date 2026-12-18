import math

BASE_MIN, BASE_FEE = 30, 1000      # 상수는 대문자 이름으로 쓰는 것이 관례
UNIT_MIN, UNIT_FEE = 10, 500
MAX_FEE = 20000


def parking_fee(minutes):
    if minutes <= BASE_MIN:
        fee = BASE_FEE
    else:
        units = math.ceil((minutes - BASE_MIN) / UNIT_MIN)   # 10분 단위 올림
        fee = BASE_FEE + units * UNIT_FEE
    return min(fee, MAX_FEE)


minutes = int(input("주차 시간(분): "))
print(f"주차 요금: {parking_fee(minutes):,}원")

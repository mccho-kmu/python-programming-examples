import math

BASE_MIN, BASE_FEE = 30, 1000
UNIT_MIN, UNIT_FEE = 10, 500
MAX_FEE = 20000


def parking_fee(minutes):
    if minutes <= BASE_MIN:
        fee = BASE_FEE
    else:
        units = math.ceil((minutes - BASE_MIN) / UNIT_MIN)
        fee = BASE_FEE + units * UNIT_FEE
    return min(fee, MAX_FEE)


# (주차 시간, 손으로 계산한 정답) — 경계값을 골라 함께 적어 둔다
tests = [(0, 1000), (30, 1000), (31, 1500), (40, 1500), (41, 2000),
         (75, 3500), (400, 19500), (410, 20000), (411, 20000),
         (1440, 20000)]
for minutes, expected in tests:
    got = parking_fee(minutes)
    mark = "OK" if got == expected else "틀림!"
    print(f"{minutes:>5}분 -> {got:>6,}원 (정답 {expected:>6,}원) {mark}")

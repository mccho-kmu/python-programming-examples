import math                             # 모듈 전체 가져오기
from random import randint, seed        # 필요한 것만 가져오기
import datetime as dt                   # 별명 붙이기

print(math.sqrt(2), math.pi)
print(math.ceil(3.2), math.floor(3.8))
print(f"{math.hypot(3, 4)}")            # 직각삼각형 빗변

seed(2026)                              # 난수 씨앗을 고정하면 매번 같은 결과
print([randint(1, 6) for _ in range(5)])

birthday = dt.date(2026, 3, 2)
print(birthday + dt.timedelta(days=100))    # 100일 뒤 날짜

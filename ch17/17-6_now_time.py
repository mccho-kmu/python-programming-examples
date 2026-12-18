from datetime import datetime
import time

now = datetime.now()
print("지금:", now.strftime("%Y-%m-%d %H:%M"))

t0 = time.time()                        # 시작 시각(초)
total = 0
for i in range(1_000_000):
    total += i
t1 = time.time()
print(f"백만 번 더하기: {t1 - t0:.3f}초 걸림")

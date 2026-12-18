readings = [62, -1, -1, 75, -1, 80]      # -1은 측정 실패
for v in readings:
    if v < 0:
        readings.remove(v)              # 도는 중에 같은 리스트에서 삭제 → 원소를 건너뛴다
print("잘못된 방법:", readings)

readings = [62, -1, -1, 75, -1, 80]
good = []
for v in readings:
    if v >= 0:
        good.append(v)                  # 새 리스트에 담는다
print("올바른 방법:", good)

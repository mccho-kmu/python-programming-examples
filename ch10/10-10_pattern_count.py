speeds = [62, 105, 88, 121, 97, 110, 74]

total = 0                           # ① 누적: 0에서 시작해 더해 간다
over = 0                            # ② 개수 세기: 0에서 시작해 1씩
for s in speeds:
    total += s
    if s > 100:
        over += 1
print(f"평균 속도: {total / len(speeds):.1f} km/h")
print(f"과속(100 초과): {over}회")

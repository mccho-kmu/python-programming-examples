speeds = [62, 105, 88, 121, 97, 110, 74]

top = speeds[0]                     # ③ 최댓값: 첫 값을 일단 최고로 정한다
for s in speeds:
    if s > top:                     # 더 큰 값을 만나면 바꾼다
        top = s
print("최고 속도:", top)
print("max()로 확인:", max(speeds))

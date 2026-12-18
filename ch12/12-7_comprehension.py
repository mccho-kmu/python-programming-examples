speeds = [60, 112, 85, 130, 64, 101]

# 반복문 버전
over = []
for s in speeds:
    if s > 100:
        over.append(s)
print(over)

# 리스트 컴프리헨션 버전 (같은 결과)
over = [s for s in speeds if s > 100]
print(over)

squares = [n ** 2 for n in range(1, 6)]
mph = [round(s * 0.621, 1) for s in speeds]     # km/h → mph 변환
print(squares)
print(mph)

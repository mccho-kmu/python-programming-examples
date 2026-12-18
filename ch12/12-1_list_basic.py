speeds = [60, 72, 85, 90, 64]
empty = []
mixed = ["IONIQ 5", 2026, 15.8, True]   # 다른 자료형도 함께 가능

print(speeds[0], speeds[-1])            # 첫 번째, 마지막
print(speeds[1:4])                      # 슬라이싱 (문자열과 같은 규칙)
print(len(speeds), sum(speeds), max(speeds), min(speeds))
print(85 in speeds)
speeds[0] = 65                          # 리스트는 원소를 바꿀 수 있다 (문자열과 다름)
print(speeds)
print(mixed, empty)

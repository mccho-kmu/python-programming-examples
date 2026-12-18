n = int(input("높이(홀수): "))
half = n // 2
for row in range(n):
    dist = abs(row - half)          # 가운데 줄에서 떨어진 거리
    print(" " * dist + "*" * (n - 2 * dist))

n = int(input("높이(홀수): "))
half = n // 2
print("row  dist  공백   별")
for row in range(n):
    dist = abs(row - half)          # 가운데 줄에서 떨어진 거리
    print(f"{row:>3} {dist:>5} {dist:>5} {n - 2 * dist:>4}")

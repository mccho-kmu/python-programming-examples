tire = [
    [35, 34, 35, 33],
    [32, 32, 30, 31],
    [36, 35, 36, 36],
]
low = 0
for r in range(len(tire)):              # 행(차량) 번호
    for c in range(len(tire[r])):       # 열(타이어) 번호
        if tire[r][c] < 32:
            print(f"차량 {r + 1}, 타이어 {c + 1}: {tire[r][c]} psi (공기압 부족)")
            low += 1
print("부족한 타이어:", low, "개")
print("행 수:", len(tire), "/ 열 수:", len(tire[0]))

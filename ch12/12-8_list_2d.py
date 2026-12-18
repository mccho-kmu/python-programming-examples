# 3대의 차량 × 4개 타이어 공기압(psi)
tire = [
    [35, 34, 35, 33],
    [32, 32, 30, 31],
    [36, 35, 36, 36],
]
for i, row in enumerate(tire, start=1):
    print(f"차량 {i}: {row} 평균 {sum(row) / len(row):.2f}")
print("2번 차량의 3번 타이어:", tire[1][2])

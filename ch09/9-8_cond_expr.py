n = 7
result = "짝수" if n % 2 == 0 else "홀수"
print(n, "은(는)", result)

for minutes in [20, 45]:
    fee = 0 if minutes <= 30 else 1000
    print(f"{minutes}분 주차: {fee}원")

price = {"Seoul": 1689, "Busan": 1652, "Daegu": 1661, "Gwangju": 1646}  # 지역별 휘발유 값(원/L)

for city in price:                      # 딕셔너리를 돌면 키가 나온다
    print(city, end=" ")
print()

total = 0
for p in price.values():                # 값만
    total += p
print(f"평균: {total / len(price):.1f}원")

cheapest = None
for city, p in price.items():           # 키와 값을 함께
    if cheapest is None or p < price[cheapest]:
        cheapest = city
print(f"가장 싼 곳: {cheapest} ({price[cheapest]}원)")

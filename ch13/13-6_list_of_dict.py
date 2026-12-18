cars = [
    {"plate": "KM1001", "model": "Avante", "km": 32000},
    {"plate": "KM2002", "model": "Sonata", "km": 81500},
    {"plate": "KM3003", "model": "IONIQ5", "km": 12700},
]
for c in cars:
    print(f"{c['plate']}  {c['model']:<8}{c['km']:>8,} km")

total = sum(c["km"] for c in cars)
oldest = max(cars, key=lambda c: c["km"])   # 주행 거리가 가장 긴 차량
print(f"총 주행 거리: {total:,} km")
print(f"가장 많이 달린 차: {oldest['plate']} ({oldest['km']:,} km)")

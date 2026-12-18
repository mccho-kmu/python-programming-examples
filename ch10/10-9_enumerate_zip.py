cars = ["Avante", "Sonata", "Kona"]
km = [32000, 81500, 12700]

for i, car in enumerate(cars, start=1):     # (번호, 원소)
    print(i, car)

for car, d in zip(cars, km):                # 두 리스트를 나란히
    print(f"{car:<8}{d:>8,} km")

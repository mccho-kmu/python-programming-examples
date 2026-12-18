import csv

total_kwh = 0.0
total_cost = 0
by_station = {}
with open("charging.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        kwh = float(row["kwh"])
        cost = int(row["cost"])
        total_kwh += kwh
        total_cost += cost
        by_station[row["station"]] = by_station.get(row["station"], 0) + 1

print(f"충전 {sum(by_station.values())}회, 총 {total_kwh:.1f} kWh, {total_cost:,}원")
print(f"kWh당 평균 요금: {total_cost / total_kwh:.0f}원")
for name, n in by_station.items():
    print(f"  {name}: {n}회")

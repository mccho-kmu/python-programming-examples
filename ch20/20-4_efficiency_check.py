trips = [{"km": 10, "fuel": 1}, {"km": 300, "fuel": 20}]

effs = [t["km"] / t["fuel"] for t in trips]
print("기록별 연비 :", effs)
print("① 연비들의 단순 평균 :", sum(effs) / len(effs))

total_km = sum(t["km"] for t in trips)
total_fuel = sum(t["fuel"] for t in trips)
print(f"② 총 거리 ÷ 총 연료 : {total_km} ÷ {total_fuel} = {total_km / total_fuel:.2f}")

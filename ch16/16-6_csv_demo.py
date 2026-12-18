import csv

records = [
    {"date": "2026-11-01", "km": 42.3, "fuel": 3.1},
    {"date": "2026-11-02", "km": 18.0, "fuel": 1.5},
    {"date": "2026-11-03", "km": 65.4, "fuel": 4.2},
]
# 쓰기: 첫 줄에 열 이름(헤더)을 쓰고, 행마다 딕셔너리 하나
with open("trips.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["date", "km", "fuel"])
    writer.writeheader()
    writer.writerows(records)

# 읽기: 각 행이 딕셔너리로 들어온다 (값은 모두 문자열!)
with open("trips.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        km, fuel = float(row["km"]), float(row["fuel"])
        print(f"{row['date']}  {km:5.1f} km  연비 {km / fuel:.1f} km/L")

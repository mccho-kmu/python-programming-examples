import csv
from pathlib import Path

FILE = Path("test_trips.csv")          # 시험용 파일 (진짜 기록 파일과 이름을 다르게)
FIELDS = ["date", "dest", "km", "fuel"]


def load_trips():
    if not FILE.exists():              # 처음 실행이면 파일이 없다
        return []
    trips = []
    with FILE.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            trips.append({"date": row["date"], "dest": row["dest"],
                          "km": float(row["km"]), "fuel": float(row["fuel"])})
    return trips


def save_trips(trips):
    with FILE.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(trips)
    print(f"  {len(trips)}건을 {FILE}에 저장했습니다.")


if FILE.exists():                      # 시험은 늘 같은 조건(파일 없음)에서 시작
    FILE.unlink()

trips = load_trips()
print("① 파일이 없을 때 불러오기:", trips)
trips.append({"date": "2026-10-30", "dest": "Seoul Station", "km": 18.0, "fuel": 1.5})
save_trips(trips)
again = load_trips()
print("② 저장한 뒤 다시 불러오기:", again)
print("③ 저장 전과 같은가?", trips == again)

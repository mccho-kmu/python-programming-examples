import csv


def make_sample(path):
    rows = [["name", "kor", "eng", "math"],
            ["Kim", 90, 85, 77], ["Lee", 72, 95, 88], ["Park", 58, 64, 61]]
    with open(path, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(rows)


def to_grade(avg):
    for cut, g in [(90, "A"), (80, "B"), (70, "C"), (60, "D")]:
        if avg >= cut:
            return g
    return "F"


def process(src, dst):
    results = []
    with open(src, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            scores = [int(row[k]) for k in ("kor", "eng", "math")]
            avg = sum(scores) / len(scores)
            results.append({**row, "avg": f"{avg:.2f}", "grade": to_grade(avg)})
    with open(dst, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)
    return results


make_sample("scores.csv")
for r in process("scores.csv", "result.csv"):
    print(f"{r['name']:<5} 평균 {r['avg']:>6} 학점 {r['grade']}")
print("result.csv에 저장했습니다.")

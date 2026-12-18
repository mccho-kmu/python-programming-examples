scores = []
for i in range(5):
    scores.append(int(input(f"{i + 1}번 학생 점수: ")))

total = sum(scores)                             # 기능 1: 합계
avg = total / len(scores)                       #         평균
print(f"합계: {total}")
print(f"평균: {avg:.2f}")

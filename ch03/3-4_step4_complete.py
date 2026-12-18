scores = []
for i in range(5):
    scores.append(int(input(f"{i + 1}번 학생 점수: ")))

avg = sum(scores) / len(scores)                 # 기능 1: 평균
best = max(scores)                              # 기능 2: 최고점
count = 0                                       # 기능 3: 평균 이상 개수
for s in scores:
    if s >= avg:
        count += 1

print(f"평균: {avg:.2f}")
print(f"최고점: {best}")
print(f"평균 이상: {count}명")

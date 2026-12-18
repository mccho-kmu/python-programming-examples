scores = []
for i in range(5):
    scores.append(int(input(f"{i + 1}번 학생 점수: ")))

avg = sum(scores) / len(scores)                 # 기능 1: 평균
best = max(scores)                              # 기능 2: 최고점
print(f"평균: {avg:.2f}")
print(f"최고점: {best}")

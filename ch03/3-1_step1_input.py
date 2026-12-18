scores = []                                     # 빈 리스트(점수를 담을 목록)
for i in range(5):                              # 5번 반복
    score = int(input(f"{i + 1}번 학생 점수: "))
    scores.append(score)                        # 리스트에 추가
print(scores)                                   # 입력이 잘 되었는지 확인

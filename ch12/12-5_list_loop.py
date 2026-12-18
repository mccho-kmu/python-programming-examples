speeds = [62, 105, 88, 121, 97, 110, 74]

for s in speeds:                        # ① 원소를 하나씩
    print(s, end=" ")
print()

for i in range(len(speeds)):            # ② 번호로 돌기 (번호가 필요할 때)
    if speeds[i] > 100:
        print(f"{i}번 기록 {speeds[i]} km/h: 과속")

over = []                               # ③ 조건에 맞는 것만 새 리스트에 모으기
for s in speeds:
    if s > 100:
        over.append(s)
print("과속 기록:", over)

mph = []                                # ④ 하나씩 바꿔서 새 리스트 만들기
for s in speeds:
    mph.append(round(s * 0.621, 1))
print("mph:", mph)

log = []                                # 주행 기록 (km)
for d in [12.5, 30.2, 8.6, 45.0]:
    log.append(d)
print("기록:", log)

log.insert(0, 5.5)                      # 맨 앞에 추가
last = log.pop()                        # 맨 뒤를 꺼냄
print("꺼낸 값:", last, "/ 남은 기록:", log)
print("정렬된 새 리스트:", sorted(log))
print("원본은 그대로:", log)
log.sort(reverse=True)                  # 원본을 내림차순 정렬
print("원본 정렬 후:", log)
print(f"평균: {sum(log) / len(log):.2f} km")

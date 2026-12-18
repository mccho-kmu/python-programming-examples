while True:                         # ④ 입력 검증: 올바른 값이 올 때까지
    score = int(input("점수(0~100): "))
    if 0 <= score <= 100:
        break
    print("  0~100 사이로 다시 입력하세요.")
print("입력된 점수:", score)

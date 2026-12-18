for dan in range(2, 5):             # 구구단 2~4단
    for k in range(1, 10):
        print(f"{dan}x{k}={dan * k:2}", end=" ")
    print()

for row in range(1, 6):             # 별 삼각형
    print("*" * row)                # 문자열 * 정수 = 반복

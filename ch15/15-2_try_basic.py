try:
    km = int(input("주행 거리(km): "))
    print("입력한 거리:", km)
except ValueError:
    print("숫자를 입력해야 합니다.")
print("프로그램 끝")                    # 예외가 나도 여기까지 온다

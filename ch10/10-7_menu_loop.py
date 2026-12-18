while True:                         # 무한 반복
    print("\n1. 시동 켜기  2. 에어컨 켜기  0. 종료")
    menu = input("선택: ")
    if menu == "0":
        break                       # 반복 탈출
    if menu not in ("1", "2"):
        print("잘못된 선택입니다.")
        continue                    # 아래를 건너뛰고 다시 메뉴로
    print("시동을 켭니다." if menu == "1" else "에어컨을 켭니다.")
print("프로그램을 종료합니다.")

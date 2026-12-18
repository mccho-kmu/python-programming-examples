day = int(input("요일 번호(1=월 ~ 7=일): "))
match day:
    case 1 | 2 | 3 | 4 | 5:
        print("평일: 출퇴근 모드")
    case 6 | 7:
        print("주말: 장거리 주행 모드")
    case _:
        print("1~7 사이로 입력하세요.")

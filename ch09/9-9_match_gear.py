gear = input("기어(P/R/N/D): ").upper()
match gear:
    case "P":
        print("주차")
    case "R":
        print("후진 - 후방 카메라 ON")
    case "N":
        print("중립")
    case "D":
        print("주행")
    case _:
        print("잘못된 입력입니다.")

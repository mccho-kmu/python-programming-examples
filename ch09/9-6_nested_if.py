speed = int(input("현재 속도(km/h): "))
seatbelt = input("안전벨트를 맸나요? (y/n): ")
if speed > 0:
    if seatbelt == "y":
        print("주행 중: 안전벨트 정상")
    else:
        print("경고: 안전벨트를 매세요!")
else:
    print("정차 중입니다.")

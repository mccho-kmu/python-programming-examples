battery = int(input("배터리 잔량(%): "))
if battery < 20:
    print("충전이 필요합니다.")
    print("가까운 충전소를 안내합니다.")
else:
    print("주행 가능합니다.")
print("현재 잔량:", battery, "%")

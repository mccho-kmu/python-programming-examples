speed = int(input("현재 속도(km/h): "))
if speed > 100:
    print("경고: 제한 속도 초과!")
elif speed >= 80:
    print("주의: 제한 속도에 가깝습니다.")
elif speed > 0:
    print("정상 주행 중입니다.")
else:
    print("정차 중입니다.")
print("안전 운전하세요.")

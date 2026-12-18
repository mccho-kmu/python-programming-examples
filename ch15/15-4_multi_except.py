try:
    km = float(input("주행 거리(km): "))
    liter = float(input("사용 연료(L): "))
    print(f"연비: {km / liter:.1f} km/L")
except ValueError:
    print("숫자를 입력하세요.")
except ZeroDivisionError:
    print("연료가 0이면 연비를 계산할 수 없습니다.")

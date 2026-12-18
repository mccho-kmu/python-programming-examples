# car_utils.py — 자동차 계산 도우미 모듈
def fuel_efficiency(km, liter):
    """연비(km/L)를 돌려준다."""
    return km / liter

def fuel_cost(km, eff, price=1700):
    """연료비(원)를 돌려준다."""
    return round(km / eff * price)

if __name__ == "__main__":              # 이 파일을 직접 실행할 때만 동작 (테스트용)
    print("car_utils 테스트:", fuel_efficiency(420, 28.5))

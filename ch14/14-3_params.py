def fuel_cost(km, eff=15.0, price=1700):
    """주행 거리(km), 연비(km/L), 기름값(원/L)으로 연료비를 계산한다."""
    liters = km / eff
    return round(liters * price)

print(fuel_cost(300))                   # 기본값 eff=15.0, price=1700 사용
print(fuel_cost(300, 12.5))             # eff만 바꿈 (위치로 전달)
print(fuel_cost(300, price=1650))       # price만 바꿈 (키워드로 전달)
print(fuel_cost(price=1650, km=300, eff=20))    # 키워드 인수는 순서 무관

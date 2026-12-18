def fuel_cost(km, eff=15.0, price=1700):
    return round(km / eff * price)

print(fuel_cost(150))
print(fuel_cost())                      # 꼭 필요한 km를 주지 않았다

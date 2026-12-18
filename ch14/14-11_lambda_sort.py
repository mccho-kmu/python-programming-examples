cars = [("Avante", 32000), ("Sonata", 81500), ("IONIQ5", 12700), ("Kona", 54300)]

def get_km(car):
    return car[1]

print(sorted(cars, key=get_km))                         # 주행 거리 기준 (함수 이름 전달)
print(sorted(cars, key=lambda c: c[1], reverse=True))   # 같은 일을 lambda로 (내림차순)
print(sorted(cars, key=lambda c: c[0]))                 # 이름 기준
print(max(cars, key=lambda c: c[1]))

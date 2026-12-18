class Car:
    def __init__(self, plate, model):
        self.plate = plate
        self.model = model

    def info(self):
        return f"{self.plate} {self.model}"

class ElectricCar(Car):                         # Car를 상속
    def __init__(self, plate, model, battery_kwh):
        super().__init__(plate, model)          # 부모의 생성자 호출
        self.battery_kwh = battery_kwh

    def info(self):                             # 메서드 재정의(오버라이딩)
        return super().info() + f" (배터리 {self.battery_kwh}kWh)"

    def range_km(self, km_per_kwh=5.5):         # 전기차에만 있는 메서드
        return self.battery_kwh * km_per_kwh

cars = [Car("KM1001", "Avante"), ElectricCar("KM3003", "IONIQ5", 77.4)]
for c in cars:
    print(c.info())                             # 같은 호출, 클래스에 따라 다른 동작
print(f"예상 주행 가능 거리: {cars[1].range_km():.0f}km")

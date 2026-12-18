class Car:
    def __init__(self, plate):
        self.plate = plate
    def fuel_type(self):
        return "휘발유"

class ElectricCar(Car):
    def fuel_type(self):                        # 부모의 메서드를 다시 정의
        return "전기"

class HybridCar(Car):
    pass                                        # 아무것도 바꾸지 않으면 부모 것을 그대로 쓴다

fleet = [Car("KM1001"), ElectricCar("KM3003"), HybridCar("KM4004")]
for c in fleet:
    print(c.plate, c.fuel_type(), isinstance(c, Car), isinstance(c, ElectricCar))

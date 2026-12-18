# 딕셔너리로 표현한 차량: 데이터만 있고, 동작은 따로 함수로
car_d = {"plate": "KM1001", "km": 32000}
def drive(car, distance):
    car["km"] += distance
drive(car_d, 50)
print("딕셔너리:", car_d["km"])

# 클래스로 표현한 차량: 데이터와 동작이 한 몸
class Car:
    def __init__(self, plate, km):
        self.plate = plate
        self.km = km
    def drive(self, distance):
        self.km += distance

car_c = Car("KM1001", 32000)
car_c.drive(50)
print("클래스:", car_c.km)

class Car:
    def __init__(self, plate, km=0):
        self.plate = plate
        self.km = km

    def drive(self, distance):
        self.km += distance

c1 = Car("12가3456", 8000)
c2 = Car("34나7890")

c1.drive(120)                   # 파이썬은 내부적으로 Car.drive(c1, 120)을 실행한다
Car.drive(c2, 35)               # 그래서 이렇게 써도 같다 (보통은 위처럼 쓴다)
print(c1.plate, c1.km)
print(c2.plate, c2.km)          # 두 객체의 속성은 서로 따로 있다

c2.km = 500                     # 속성은 바깥에서 읽고 바꿀 수도 있다
print(c2.km, c1.km)

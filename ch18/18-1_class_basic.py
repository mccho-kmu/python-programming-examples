class Car:
    def __init__(self, plate, model, km=0):    # 객체를 만들 때 자동 실행 (생성자)
        self.plate = plate                      # 속성(attribute)
        self.model = model
        self.km = km

    def drive(self, distance):                 # 메서드(method)
        self.km += distance
        print(f"{self.plate}: {distance}km 주행 → 누적 {self.km}km")

    def __str__(self):                         # print()로 출력할 때의 모양
        return f"[{self.plate}] {self.model}, {self.km:,}km"

c1 = Car("12가3456", "IONIQ 5", 8000)          # 객체 생성
c2 = Car("34나7890", "Avante")

c1.drive(120)
c2.drive(35)
c2.drive(40)
print(c1)
print(c2)

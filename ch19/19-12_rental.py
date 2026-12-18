class Car:
    def __init__(self, plate, model):
        self.plate = plate
        self.model = model
        self.rented = False

    def __str__(self):
        state = "대여 중" if self.rented else "대여 가능"
        return f"{self.plate} {self.model:<8} [{state}]"


class RentalShop:
    def __init__(self):
        self.cars = []

    def add(self, car):
        self.cars.append(car)

    def find(self, plate):
        for car in self.cars:
            if car.plate == plate:
                return car
        return None

    def rent(self, plate):
        car = self.find(plate)
        if car is None:
            print(f"  {plate}: 등록되지 않은 차량")
            return False
        if car.rented:
            print(f"  {plate}: 이미 대여 중")
            return False
        car.rented = True
        print(f"  {plate}: 대여 완료")
        return True

    def give_back(self, plate):
        car = self.find(plate)
        if car is None or not car.rented:
            print(f"  {plate}: 반납할 수 없음")
            return False
        car.rented = False
        print(f"  {plate}: 반납 완료")
        return True

    def available(self):
        return [c for c in self.cars if not c.rented]


shop = RentalShop()
for plate, model in [("KM1001", "Avante"), ("KM2002", "Sonata"), ("KM3003", "IONIQ5")]:
    shop.add(Car(plate, model))

shop.rent("KM2002")
shop.rent("KM2002")          # 이미 대여 중
shop.rent("KM9999")          # 없는 차량
shop.give_back("KM1001")     # 대여하지 않은 차
print("대여 가능 차량:")
for c in shop.available():
    print("  ", c)

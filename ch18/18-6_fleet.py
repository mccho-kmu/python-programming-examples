class Car:
    def __init__(self, plate, model, km=0):
        self.plate = plate
        self.model = model
        self.km = km
        self.services = []                      # 정비 기록 리스트

    def add_service(self, item, cost):
        self.services.append((item, cost))

    def total_cost(self):
        return sum(cost for _, cost in self.services)

fleet = [Car("KM1001", "Avante", 32000), Car("KM2002", "Sonata", 81500)]
fleet[0].add_service("Engine oil", 89000)
fleet[1].add_service("Tire", 480000)
fleet[1].add_service("Brake pad", 150000)

for car in fleet:
    print(f"{car.plate} {car.model:<7} 정비 {len(car.services)}건, {car.total_cost():,}원")

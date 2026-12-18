class Car:
    def __init__(self, plate, model):
        self.plate = plate
        self.model = model

c = Car("12가3456", "IONIQ 5")
print(c)                        # __str__이 없으면 알아보기 어려운 모양으로 나온다
print(c.plate, c.model)

class Car:
    def __init__(self, plate):
        self.plate = plate

    def drive(distance):        # self를 빠뜨렸다
        print(distance, "km 주행")

c = Car("12가3456")
c.drive(120)

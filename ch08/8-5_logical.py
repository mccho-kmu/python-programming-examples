speed = 30
seatbelt = False
door_open = False

print(speed > 0 and seatbelt)           # 달리는 중이고 안전벨트를 맸는가?
print(door_open or not seatbelt)        # 경고를 띄워야 하는가?
print(not door_open)
print(True and True, True and False, False or True, False or False)

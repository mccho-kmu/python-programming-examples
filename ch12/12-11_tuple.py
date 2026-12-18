point = (37.61, 126.99)                 # (위도, 경도)
lat, lon = point                        # 언패킹
print(f"위도 {lat}, 경도 {lon}")

car = ("KM1001", "Avante", 32000)
plate, model, km = car
print(plate, model, km)

records = [("Mon", 12.5), ("Tue", 30.2), ("Wed", 8.7)]
for day, dist in records:               # 반복문에서 바로 언패킹
    print(day, dist)

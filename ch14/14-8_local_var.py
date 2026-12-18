def trip():
    trip_km = 42                        # 함수 안에서 만든 지역 변수
    print("함수 안:", trip_km)

trip()
print("함수 밖:", trip_km)              # 함수가 끝나면 사라진다

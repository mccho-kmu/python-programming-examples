car = {"plate": "12가3456", "model": "IONIQ 5", "year": 2026, "km": 8120}
print(car["model"])                     # 키로 값 조회
car["km"] = 9050                        # 값 수정
car["color"] = "white"                  # 새 키 추가
del car["year"]                         # 삭제
print(car)
print("model" in car, "year" in car)    # 키가 있는지 검사
print(car.get("owner"))                 # 없는 키 → None (오류 없음)
print(car.get("owner", "미등록"))       # 없을 때 기본값
for key, value in car.items():          # 키와 값을 함께 순회
    print(f"{key:>6}: {value}")

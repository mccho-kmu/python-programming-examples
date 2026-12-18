car = {"plate": "12가3456", "model": "IONIQ 5"}
print(car.get("owner", "미등록"))       # get은 없는 키에도 오류가 나지 않는다
print(car["owner"])                     # [ ]로 없는 키를 찾으면 오류

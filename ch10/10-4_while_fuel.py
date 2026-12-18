total = 0
count = 0
fuel = int(input("주유량(L, 0이면 종료): "))
while fuel != 0:
    total += fuel
    count += 1
    fuel = int(input("주유량(L, 0이면 종료): "))
print(f"총 {count}회, 합계 {total}L")

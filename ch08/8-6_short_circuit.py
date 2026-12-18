fuel = 0
km = 100
# and는 왼쪽이 거짓이면 오른쪽을 계산하지 않는다 → 0으로 나누는 일을 막는다
print(fuel != 0 and km / fuel > 10)

name = ""
print(name or "(이름 없음)")             # 왼쪽이 거짓(빈 문자열)이면 오른쪽 값
print("홍길동" or "(이름 없음)")         # 왼쪽이 참이면 왼쪽 값

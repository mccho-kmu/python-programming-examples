import random

answer = random.randint(1, 100)
tries = 0
print("1~100 사이의 숫자를 맞혀 보세요!")

while True:
    try:
        guess = int(input("입력: "))
    except ValueError:
        print("숫자를 입력하세요.")
        continue
    tries += 1
    if guess < answer:
        print("UP")
    elif guess > answer:
        print("DOWN")
    else:
        print(f"정답! {tries}번 만에 맞혔습니다.")
        break

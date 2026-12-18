import random

random.seed(7)                          # 씨앗을 고정해 매번 같은 결과가 나오게 한다
print(random.randint(1, 6))             # 1~6 정수 하나
print(round(random.random(), 3))        # 0 이상 1 미만 실수
cars = ["Avante", "Sonata", "Kona", "IONIQ5", "EV6"]
print(random.choice(cars))              # 하나 고르기
print(random.sample(range(1, 46), 6))   # 중복 없이 6개 (로또)
random.shuffle(cars)                    # 순서 섞기 (원본을 바꿈)
print(cars)

def factorial(n):
    if n <= 1:                          # 기저 조건
        return 1
    return n * factorial(n - 1)         # n! = n × (n-1)!

for i in [1, 5, 10, 20]:
    print(f"{i}! = {factorial(i)}")

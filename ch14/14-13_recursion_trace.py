def factorial(n, depth=0):
    pad = "  " * depth                  # 깊이만큼 들여 써서 보여 준다
    print(f"{pad}factorial({n}) 호출")
    if n <= 1:
        print(f"{pad}→ 1 돌려줌")
        return 1
    result = n * factorial(n - 1, depth + 1)
    print(f"{pad}→ {result} 돌려줌")
    return result

factorial(4)

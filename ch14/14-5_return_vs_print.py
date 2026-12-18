def add_print(a, b):
    print("계산 결과:", a + b)          # 화면에 보여 주기만 한다

def add_return(a, b):
    return a + b                        # 결과를 돌려준다

x = add_print(2, 3)
y = add_return(2, 3)
print("x =", x)                         # 돌려준 값이 없으므로 None
print("y =", y)
print("y * 10 =", y * 10)               # 돌려받은 값은 다른 계산에 쓸 수 있다

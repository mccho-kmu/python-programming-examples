a = [1, 2, 3]
b = a                       # 같은 리스트에 이름표 하나 더
c = a.copy()                # 새 리스트로 복사
b.append(4)
print("a:", a)              # a도 바뀌었다!
print("c:", c)              # 복사본은 그대로
print(a is b, a is c)

grid = [[0] * 3] * 3        # 잘못된 2차원 리스트: 같은 행 3번 참조
grid[0][0] = 9
print(grid)                 # 모든 행이 바뀐다!

grid = [[0] * 3 for _ in range(3)]  # 올바른 방법: 행을 따로 만든다
grid[0][0] = 9
print(grid)

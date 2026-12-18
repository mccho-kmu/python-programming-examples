a = [30, 10, 20]
b = sorted(a)                   # 새 리스트를 돌려준다
print("a:", a, "/ b:", b)

result = a.sort()               # sort()는 원본을 정렬하고 None을 돌려준다
print("a:", a, "/ result:", result)

a = a.sort()                    # 이렇게 쓰면 a가 None이 되어 버린다!
print("a:", a)

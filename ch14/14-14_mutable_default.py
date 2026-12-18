def add_bad(item, box=[]):              # 기본값 리스트가 한 번만 만들어진다
    box.append(item)
    return box

print(add_bad("A"))
print(add_bad("B"))                     # 앞의 "A"가 남아 있다!

def add_good(item, box=None):
    if box is None:
        box = []                        # 호출할 때마다 새 리스트
    box.append(item)
    return box

print(add_good("A"))
print(add_good("B"))

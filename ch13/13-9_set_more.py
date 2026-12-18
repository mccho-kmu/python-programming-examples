tags = set()                            # 빈 집합은 set()
tags.add("EV")
tags.add("SUV")
tags.add("EV")                          # 이미 있으면 그대로
print(sorted(tags), len(tags))
print("EV" in tags)
tags.remove("SUV")
print(sorted(tags))

empty = {}
print(type(empty), type(set()))         # {}는 빈 딕셔너리!
print(sorted({3, 1, 2, 3, 1}))          # 숫자 집합도 정렬해서 보기

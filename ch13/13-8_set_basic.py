visits = ["Seoul", "Busan", "Seoul", "Daegu", "Busan", "Seoul"]
unique = set(visits)                    # 중복 제거
print(sorted(unique), len(unique))

a_options = {"sunroof", "HUD", "ADAS"}
b_options = {"ADAS", "heated seat", "HUD"}
print(sorted(a_options & b_options))    # 교집합: 둘 다 있는 옵션
print(sorted(a_options | b_options))    # 합집합
print(sorted(a_options - b_options))    # 차집합: A에만 있는 옵션

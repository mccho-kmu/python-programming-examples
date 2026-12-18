score = int(input("점수: "))
if score >= 60:         # 순서를 거꾸로 썼다
    grade = "D"
elif score >= 70:
    grade = "C"
elif score >= 80:
    grade = "B"
elif score >= 90:
    grade = "A"
else:
    grade = "F"
print(f"학점: {grade}")

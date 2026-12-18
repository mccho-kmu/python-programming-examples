score = int(input("점수: "))
if score >= 90:
    grade = "A"
elif score >= 80:       # 이미 90 미만인 경우만 여기로 온다
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"
print(f"학점: {grade}")

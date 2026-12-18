def grade(score):
    if score < 0 or score > 100:
        return "잘못된 점수"            # return을 만나면 함수가 바로 끝난다
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    return "C 이하"

for s in [95, 84, 61, 150]:
    print(s, grade(s))

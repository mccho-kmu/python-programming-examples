car = {"plate": "12가3456", "model": "IONIQ 5"}

# ① if로 미리 검사: 흔히 일어나는 상황
if "owner" in car:
    print("소유자:", car["owner"])
else:
    print("소유자 정보 없음")

# ② try로 처리: 미리 검사하기 어려운 상황 (문자열이 숫자 모양인지)
for text in ["42", "4.2", "사십"]:
    try:
        print(text, "→", float(text))
    except ValueError:
        print(text, "→ 숫자가 아님")

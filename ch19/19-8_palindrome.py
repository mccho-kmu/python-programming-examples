def is_palindrome(sentence):
    cleaned = "".join(ch.lower() for ch in sentence if ch.isalnum())
    return cleaned == cleaned[::-1]


text = input("문장: ")
print("회문입니다." if is_palindrome(text) else "회문이 아닙니다.")

for t in ["Level", "Never odd or even", "Kookmin"]:     # 추가 테스트
    print(f"{t!r}: {is_palindrome(t)}")

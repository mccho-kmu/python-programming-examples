text = input("문장: ")
letters = [ch for ch in text if ch.isalnum()]      # ① 영문자·숫자만 고르기
print("① 고른 글자 :", letters)
joined = "".join(letters)                          # ② 하나의 문자열로 잇기
print("② 이어 붙임 :", joined)
cleaned = joined.lower()                           # ③ 소문자로 통일
print("③ 소문자로  :", cleaned)
print("④ 뒤집기    :", cleaned[::-1])               # ④ 거꾸로 읽기
print("⑤ 같은가?   :", cleaned == cleaned[::-1])

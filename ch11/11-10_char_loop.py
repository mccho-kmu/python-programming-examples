text = "Autonomous Driving 2026"
upper = digits = spaces = 0
for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.isdigit():
        digits += 1
    elif ch == " ":
        spaces += 1
print(f"대문자 {upper}개, 숫자 {digits}개, 공백 {spaces}개")

vowels = "aeiou"
count = 0
for ch in text.lower():
    if ch in vowels:
        count += 1
print(f"모음 {count}개")

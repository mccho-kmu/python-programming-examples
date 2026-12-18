raw = "  hyundai, IONIQ 5, 2026, EV  "
parts = raw.strip().split(", ")     # 앞뒤 공백 제거 후 쉼표로 나누기
print(parts)

brand = parts[0].capitalize()       # 첫 글자만 대문자
model = parts[1]
year = int(parts[2])
print(f"{brand} {model} ({year}년식)")
print(" / ".join(parts))            # 다시 이어 붙이기
print(model.replace(" ", ""))       # 공백 없애기
print("EV" in raw, raw.lower().count("i"))  # 포함 여부, 소문자로 바꾼 뒤 i의 개수

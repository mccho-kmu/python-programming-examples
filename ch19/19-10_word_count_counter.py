from collections import Counter

text = """Autonomous vehicles use sensors. The sensors collect data,
and the data is processed by software. The software decides how the
vehicle moves. Safe software needs good data."""

for mark in ",.":
    text = text.replace(mark, " ")
words = text.lower().split()

count = Counter(words)                  # 개수 세기를 한 줄로
print(count.most_common(3))             # 가장 많은 것 3개
print("sensors:", count["sensors"], "/ car:", count["car"])

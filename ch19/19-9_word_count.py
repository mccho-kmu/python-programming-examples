text = """Autonomous vehicles use sensors. The sensors collect data,
and the data is processed by software. The software decides how the
vehicle moves. Safe software needs good data."""

for mark in ",.":
    text = text.replace(mark, " ")
words = text.lower().split()

count = {}
for w in words:
    count[w] = count.get(w, 0) + 1

top3 = sorted(count.items(), key=lambda item: item[1], reverse=True)[:3]
print(f"전체 단어 {len(words)}개, 서로 다른 단어 {len(count)}개")
for rank, (word, n) in enumerate(top3, start=1):
    print(f"{rank}위: {word} ({n}회)")

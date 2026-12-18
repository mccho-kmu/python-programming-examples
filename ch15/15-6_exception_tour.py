tests = [
    lambda: int("abc"),
    lambda: "나이" + 20,
    lambda: 10 / 0,
    lambda: [1, 2][5],
    lambda: {"a": 1}["b"],
    lambda: open("없는파일.txt", encoding="utf-8"),
]
for t in tests:
    try:
        t()
    except Exception as e:               # 어떤 예외든 받아서 이름과 메시지를 본다
        print(f"{type(e).__name__:<18} {e}")

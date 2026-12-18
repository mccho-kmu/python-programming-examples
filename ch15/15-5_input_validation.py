def read_int(prompt, lo, hi):
    """lo 이상 hi 이하의 정수가 입력될 때까지 반복해서 묻는다."""
    while True:
        text = input(prompt)
        try:
            value = int(text)
        except ValueError:
            print(f"  '{text}'은(는) 정수가 아닙니다.")
            continue
        if lo <= value <= hi:
            return value
        print(f"  {lo}~{hi} 사이로 입력하세요.")

score = read_int("점수(0~100): ", 0, 100)
print(f"입력된 점수: {score}")

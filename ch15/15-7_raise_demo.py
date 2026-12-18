def set_speed(kmh):
    if kmh < 0:
        raise ValueError(f"속도는 음수일 수 없습니다: {kmh}")
    return kmh

for v in [60, -5]:
    try:
        print("설정 속도:", set_speed(v))
    except ValueError as e:             # as e: 예외 메시지를 변수로 받기
        print("오류:", e)

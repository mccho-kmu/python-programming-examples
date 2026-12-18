def set_speed(kmh):
    if kmh < 0:
        raise ValueError(f"속도는 음수일 수 없습니다: {kmh}")
    return kmh

print(set_speed(80))
print(set_speed(-10))                   # 아무도 잡지 않으면 프로그램이 멈춘다

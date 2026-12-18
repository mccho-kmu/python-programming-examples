readings = [62, -1, 75, 80, -1, 250, 70]    # 속도 센서 값 (-1은 측정 실패)
for v in readings:
    if v < 0:
        print("  측정 실패 → 건너뜀")
        continue                    # 이번 값은 건너뛰고 다음 값으로
    if v > 200:
        print(f"  {v}: 센서 이상 → 기록 중단")
        break                       # 반복 전체를 끝낸다
    print(f"속도 {v} km/h 기록")
print("기록 종료")

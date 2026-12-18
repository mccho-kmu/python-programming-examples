speeds = [62, 105, 88]
try:
    avg = sum(speds) / len(speeds)      # 변수 이름 오타(speds)!
    print("평균:", avg)
except:                                 # 모든 예외를 삼킨다
    print("입력 데이터에 문제가 있습니다.")   # 진짜 원인(오타)이 가려진다

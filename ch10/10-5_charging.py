battery = 20                        # 현재 잔량(%)
minutes = 0
while battery < 80:                 # 80%가 될 때까지 충전
    battery += 15                   # 10분마다 15%씩 오른다고 가정
    minutes += 10
    print(f"{minutes:3}분: {battery}%")
print(f"충전 완료: {minutes}분 걸림 (잔량 {battery}%)")

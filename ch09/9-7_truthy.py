name = input("이름(그냥 엔터 가능): ")
if name:                        # 빈 문자열이면 거짓
    print(f"{name}님, 환영합니다.")
else:
    print("이름이 입력되지 않았습니다.")

warnings = []
if not warnings:                # 빈 리스트이면 거짓
    print("경고 없음")

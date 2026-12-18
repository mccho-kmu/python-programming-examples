def km_to_mile(km):
    """킬로미터를 마일로 바꿔 돌려준다."""   # 독스트링: 함수 설명
    return km * 0.621371

def print_line(n=30, ch="*"):           # 기본값이 있는 매개변수
    print(ch * n)

print_line()
print(f"42.195 km = {km_to_mile(42.195):.3f} mile")
print(f"100 km = {km_to_mile(100):.3f} mile")
print_line(20, "=")
print_line(ch="-")                      # 키워드 인수: 이름을 지정해서 전달

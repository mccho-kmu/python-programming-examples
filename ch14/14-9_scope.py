total_km = 0                            # 전역 변수

def drive_bad(km):
    global total_km                     # 전역 변수를 바꾸겠다고 선언 (권장하지 않음)
    total_km += km

def drive_good(total, km):              # 권장: 받아서 계산하고 돌려준다
    return total + km

drive_bad(12)
print("전역 방식:", total_km)

my_total = 0
my_total = drive_good(my_total, 12)
my_total = drive_good(my_total, 30)
print("반환 방식:", my_total)

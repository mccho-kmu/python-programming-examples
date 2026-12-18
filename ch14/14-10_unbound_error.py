total_km = 0

def drive(km):
    total_km += km                      # global 없이 전역 변수를 바꾸려 함

drive(12)

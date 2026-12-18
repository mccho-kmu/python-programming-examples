def read_int(prompt, lo, hi):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("  정수를 입력하세요.")
            continue
        if lo <= value <= hi:
            return value
        print(f"  {lo}~{hi} 사이로 입력하세요.")


def main():
    print("=== 주행 기록 관리 (v1: 메뉴 뼈대) ===")
    while True:
        print("\n1.추가 2.목록 3.통계 4.검색 0.저장 후 종료")
        choice = read_int("선택: ", 0, 4)
        if choice == 0:
            print("  종료합니다.")
            break
        print(f"  {choice}번 기능은 준비 중입니다.")


if __name__ == "__main__":
    main()

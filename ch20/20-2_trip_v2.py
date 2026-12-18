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


def read_float(prompt, lo, hi):
    while True:
        try:
            value = float(input(prompt))
        except ValueError:
            print("  숫자를 입력하세요.")
            continue
        if lo <= value <= hi:
            return value
        print(f"  {lo}~{hi} 사이로 입력하세요.")


def add_trip(trips):
    trip = {
        "date": input("날짜(YYYY-MM-DD): ").strip(),        # 아직 형식 검사 없음
        "dest": input("목적지: ").strip() or "(none)",
        "km": read_float("주행 거리(km): ", 0.1, 2000),
        "fuel": read_float("사용 연료(L): ", 0.01, 200),
    }
    trips.append(trip)
    print(f"  추가 완료 (총 {len(trips)}건)")


def print_trips(trips):
    if not trips:
        print("  기록이 없습니다.")
        return
    print(f"  {'No':>3} {'Date':<10} {'Destination':<14}{'km':>7}{'L':>6}{'km/L':>7}")
    for i, t in enumerate(sorted(trips, key=lambda t: t["date"]), start=1):
        eff = t["km"] / t["fuel"]
        print(f"  {i:>3} {t['date']:<10} {t['dest']:<14}{t['km']:>7.1f}{t['fuel']:>6.1f}{eff:>7.1f}")


def main():
    trips = []
    print("=== 주행 기록 관리 (v2: 추가와 목록) ===")
    while True:
        print("\n1.추가 2.목록 3.통계 4.검색 0.저장 후 종료")
        choice = read_int("선택: ", 0, 4)
        if choice == 0:
            print("  종료합니다.")
            break
        elif choice == 1:
            add_trip(trips)
        elif choice == 2:
            print_trips(trips)
        else:
            print(f"  {choice}번 기능은 준비 중입니다.")


if __name__ == "__main__":
    main()

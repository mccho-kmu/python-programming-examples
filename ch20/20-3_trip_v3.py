from datetime import date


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


def read_date(prompt):                                     # v3에서 추가
    while True:
        text = input(prompt).strip()
        try:
            d = date.fromisoformat(text)    # 형식이 틀리거나 없는 날짜면 ValueError
            return d.isoformat()            # 늘 YYYY-MM-DD 모양으로 돌려준다
        except ValueError:
            print("  YYYY-MM-DD 형식으로 입력하세요. 예: 2026-11-24")


def add_trip(trips):
    trip = {
        "date": read_date("날짜(YYYY-MM-DD): "),            # v3에서 바꿈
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


def show_stats(trips):                                     # v3에서 추가
    if not trips:
        print("  기록이 없습니다.")
        return
    total_km = sum(t["km"] for t in trips)
    total_fuel = sum(t["fuel"] for t in trips)
    longest = max(trips, key=lambda t: t["km"])
    print(f"  주행 횟수 : {len(trips)}회")
    print(f"  총 거리   : {total_km:,.1f} km (연료 {total_fuel:.1f} L)")
    print(f"  평균 연비 : {total_km / total_fuel:.2f} km/L")
    print(f"  최장 주행 : {longest['date']} {longest['dest']} ({longest['km']:.1f} km)")


def search_dest(trips):                                    # v3에서 추가
    key = input("검색어: ").strip().lower()
    found = [t for t in trips if key in t["dest"].lower()]
    if found:
        print_trips(found)
    else:
        print("  해당하는 기록이 없습니다.")


def main():
    trips = []
    print("=== 주행 기록 관리 (v3: 통계와 검색) ===")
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
        elif choice == 3:
            show_stats(trips)
        else:
            search_dest(trips)


if __name__ == "__main__":
    main()

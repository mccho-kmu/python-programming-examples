LOW_LEVEL = 20


def average(values):
    return sum(values) / len(values)


def min_with_index(values):
    best_i = 0
    for i, v in enumerate(values):
        if v < values[best_i]:
            best_i = i
    return values[best_i], best_i + 1        # (최솟값, 1부터 센 순번)


def count_low(values, level=LOW_LEVEL):
    return len([v for v in values if v < level])


def print_bars(values):
    for i, v in enumerate(values, start=1):
        print(f"{i:>2} {v:>3}% {'#' * (v // 10)}")


battery = [92, 81, 67, 45, 18, 88, 74, 15, 33, 60]
low_value, low_no = min_with_index(battery)
print(f"평균 잔량 : {average(battery):.1f}%")
print(f"최저 잔량 : {low_value}% ({low_no}번째 기록)")
print(f"{LOW_LEVEL}% 미만 : {count_low(battery)}회")
print_bars(battery)

def stats(values):
    return min(values), max(values), sum(values) / len(values)

temps = [21, 25, 19, 30, 27, 18, 24]
lo, hi, avg = stats(temps)
print(f"최저 {lo}도, 최고 {hi}도, 평균 {avg:.1f}도")
print(stats(temps))                     # 여러 값은 튜플로 묶여 돌아온다

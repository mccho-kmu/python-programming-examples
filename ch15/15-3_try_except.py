def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("  0으로 나눌 수 없습니다.")
        return None
    else:
        return result
    finally:
        print(f"  계산 시도: {a} / {b}")

print(safe_divide(10, 4))
print(safe_divide(10, 0))

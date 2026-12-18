for plate in ["12가3456", "123나4567", "12A3456", "1가3456"]:
    front, mid, back = plate[:-5], plate[-5], plate[-4:]
    ok = front.isdigit() and len(front) in (2, 3) and ("가" <= mid <= "힣") and back.isdigit()
    print(plate, "→", "올바른 형식" if ok else "형식 오류")

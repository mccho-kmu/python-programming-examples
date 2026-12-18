code = "KM1001"
print(code.startswith("KM"), code.endswith("01"))
print(code[2:].isdigit(), code.isalpha(), "abc".isalpha())
print("Kona".find("n"), "Kona".find("z"))   # 위치, 없으면 -1
print("banana".count("a"))
print("  gas car  ".strip().replace("gas", "EV"))
print("Ev".upper(), "Ev".lower())
print("2026-11-29".split("-"))
print("-".join(["2026", "11", "29"]))

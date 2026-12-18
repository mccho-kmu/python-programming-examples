total = 0
for i in range(1, 11):              # 1부터 10까지
    total += i
print("1~10의 합:", total)

for ch in "EV6":                    # 문자열에서 한 글자씩
    print(ch, end=" ")
print()

for car in ["Avante", "Sonata", "Kona"]:    # 리스트에서 하나씩
    print(f"{car} 점검 완료")

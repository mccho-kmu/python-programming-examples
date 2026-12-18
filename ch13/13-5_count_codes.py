# 정비소에 들어온 고장 코드 기록
codes = ["P0301", "P0420", "P0301", "P0171", "P0301", "P0420", "P0128"]
count = {}
for c in codes:
    count[c] = count.get(c, 0) + 1      # 없으면 0에서 시작
print(count)

# 많이 나온 순서로 정렬 (값 기준)
for code, n in sorted(count.items(), key=lambda item: item[1], reverse=True):
    print(f"{code}: {'#' * n} ({n}회)")

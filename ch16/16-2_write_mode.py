with open("memo.txt", "w", encoding="utf-8") as f:
    f.write("첫 번째 기록\n")
    f.write("두 번째 기록\n")

with open("memo.txt", "w", encoding="utf-8") as f:     # 다시 "w"로 열면?
    f.write("새 기록\n")
print("저장 완료")

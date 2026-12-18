from datetime import date, timedelta

start = date(2026, 3, 2)                # 개강일
end = date(2026, 6, 19)                 # 종강일
print(end - start)                      # 날짜끼리 빼면 기간
print((end - start).days, "일")
print(start + timedelta(weeks=8))       # 8주 뒤
print(start.weekday())                  # 요일 번호 (월=0 ... 일=6)
print(start.strftime("%Y년 %m월 %d일"))  # 원하는 모양의 글자로
print(date.fromisoformat("2026-11-24")) # 글자 → 날짜

import statistics as st

speeds = [62, 105, 88, 121, 97, 110, 74]
print("평균:", round(st.mean(speeds), 1))
print("중앙값:", st.median(speeds))
print("표준편차:", round(st.stdev(speeds), 1))
print("최빈값:", st.mode([3, 1, 3, 2, 3, 1]))

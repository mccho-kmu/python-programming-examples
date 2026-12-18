a = "IONIQ 5"                       # 큰따옴표
b = 'Avante'                        # 작은따옴표
c = "It's EV"                       # 안에 작은따옴표가 있으면 큰따옴표로
d = """여러 줄 문자열은
따옴표 세 개로 감싼다.
줄바꿈이 그대로 들어간다."""
print(a, b, c)
print(d)
print(len(a), len(d))               # 길이(글자 수). 공백과 줄바꿈도 한 글자
empty = ""                          # 빈 문자열
print(len(empty))

import sys
import platform

print("파이썬 버전 :", platform.python_version())
print("3.10 이상인가?:", sys.version_info >= (3, 10))
print("운영체제    :", platform.system())
print("한글 출력   : 가나다라 국민대학교 IONIQ 5")
print("계산 확인   :", 7 / 2, 7 // 2, 2 ** 100)

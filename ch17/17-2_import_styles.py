import math
print(math.sqrt(16))                    # ① 모듈이름.기능

from math import sqrt
print(sqrt(16))                         # ② 이름만으로 바로

import math as m
print(m.sqrt(16))                       # ③ 별명.기능

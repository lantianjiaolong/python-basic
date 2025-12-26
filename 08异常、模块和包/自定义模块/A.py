"""
import A
A.A1()
A.A2()
...

from A import A1
A1()


"""

# import B
#
# B.say_hi()
# B.wangwang()
# print(B.add(3, 4))
# print(B.name)
# print(B.age)
# print(B.height)

# from B import say_hi, wangwang, add
# say_hi()
# wangwang()
# print(add(3, 4))

# 不推荐，可读性差，容易和其他模块冲突
# from B import *
# say_hi()
# wangwang()
# print(add(3, 4))
# print(name)      # 比如其他模块也有name，则二者冲突
# print(age)
# print(height)

# import B

# 如果导入同名的功能，则后导入的生效
# from B import wangwang
# from C import wangwang
# wangwang()


from C import *
from C import miaomiao
wangwang()
hi()
info()
miaomiao()  # NameError: name 'miaomiao' is not defined


"""
import 和 from 语句中
. 是用来区分层级的
"""
# compute/time.py    time.py
# import compute.time
# import show.time

# import my_package.module1 as m1
# import my_package.module2 as m2

# my_package.module1.hi()
# my_package.module2.haha()
# m1.hi()
# m2.haha()


# from my_package import module1
# module1.hi()
# from my_package.module1 import hi
# hi()


# 包中的__init__.py中的__all__内置变量控制模块的导入
# from my_package import *
# module1.hi()   # NameError: name 'module1' is not defined
# module2.haha()  # NameError: name 'module2' is not defined. Did you mean: 'module1'?

from my_package import module1, module2
module1.hi()
module2.haha()

"""
service.xxxx
dao.xxxx
lib.xxxx
utils.xxxx
"""
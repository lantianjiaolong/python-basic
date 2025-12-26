
"""
import 模块名
模块名: 文件名
import time
本质就是导入一个叫做 time.py 的文件，这个time.py是Python官方自带的

导入后就可以用
模块名.函数
模块名.变量
模块名.类（暂时没学）
"""

import time as t  # 别名
import random

print(t.time())     # t是别名， t.time等于time.time()
print(random.randint(1, 10))  # 生产随机整数

print("hehe")
t.sleep(5)
print("haha")




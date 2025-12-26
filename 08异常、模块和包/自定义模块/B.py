

def say_hi():
    print("hello world")


def wangwang():
    print("汪汪")


def add(x, y):
    return x + y


name = "周杰轮"
age = 11
height = 172.56


# 如果本文件被直接执行，则内置变量 __name__ 会被赋值为："__main__"
# 如果本文件被import或from导入，则内置变量 __name__ 会被赋值为：文件名称
# __name__ 是Python内置变量，任何代码文件都有
# 我们可以通过读取这个变量的值，从而确定这个代码文件是：被人导入了，还是被作为程序执行了
print(__name__)
if __name__ == '__main__':
    wangwang()    # 用于测试函数的功能
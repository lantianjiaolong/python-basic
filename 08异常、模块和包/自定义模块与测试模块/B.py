

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    return a / b

# 如果本文件被直接执行，则内置变量 __name__ 会被赋值为："__main__"
# 如果本文件被import或from导入，则内置变量 __name__ 会被赋值为：文件名称
# __name__ 是Python内置变量，任何代码文件都有
# 我们可以通过读取这个变量的值，从而确定这个代码文件是：被人导入了，还是被作为程序执行了
print(__name__)
if __name__ == '__main__':
    print(add(1, 2))
    print(sub(1, 2))
    print(mul(1, 2))
    print(div(1, 2))
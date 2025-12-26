

def add(x, y):
    print("函数执行开始")
    result = x + y
    return result
    print("函数执行结束")     # return 后的代码不会执行


# print(add(1, 2))
r = add(5, 3)   # return 向调用方提供结果，add(5, 3)就等于8
print(r)

num = int("123")    # 变量用于接收函数的返回值


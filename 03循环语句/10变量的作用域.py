

num = 10    # 循环外预先定义全局变量

for i in range(5):
    age = 11      # 循环内定义局部变量
    print(num)    # 访问全局变量


print(age)        # 循环外访问局部变量，可以访问，不建议这样写


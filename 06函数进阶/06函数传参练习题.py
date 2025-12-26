"""
声明一个函数，接收用户姓名和年龄，以及以不定长方式接收爱好，和以不定长（字典）形式接收用户传入的任意其它信息。

输出内容：
我是[name]，年龄[age]岁，我的爱好有：xxx，xxx，xxx，......
我的其它信息：K: V、K: V、......
"""

def func(name, age, *args, **kwargs):
    print(f"我是{name}，年龄{age}岁，我的爱好有：", end="")
    for i in args:          # args是元组
        print(i, end=" ")

    print()
    print("我的其它信息：", end=" ")

    for key in kwargs:      # kwargs是字典
        print(f"{key}: {kwargs[key]}", end="、")

    print()


func("周杰轮", 11, "唱歌", "rap", "跳舞", "打篮球", addr="石岩", id=123, money=20000)


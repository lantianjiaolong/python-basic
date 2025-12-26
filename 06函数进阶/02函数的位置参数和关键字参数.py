

def user_info(name, age, gender):
    print(f"我是{name}，今年{age}岁，性别{gender}")


# 位置调用（位置参数） 要做到实参和形参 一一对应
user_info("小明", 20, "男")    # 我是小明，今年20岁，性别男
# user_info(20, '小美', '女')    # 我是20，今年小美岁，性别女


# 关键字调用（关键字参数）
# 语法：user_info(形参=实参, ......)
user_info(name="小王", age=20, gender="男")
# 关键字参数顺序可以错乱，因为明确指定了 实参对应的形参
user_info(name="小美", gender="女", age=20)
user_info(age=22, name="小新", gender="男")
user_info(age=21, gender="男", name="小刘")
user_info(gender="女", age=23, name="小张")
user_info(gender="男", name="小李", age=20)


# 混用
user_info("小强", gender="男", age=11)
# 如果混用，位置参数必须在关键字参数的左侧
# 错误写法
# user_info(gender="男", 11, name="周杰轮")  # SyntaxError: positional argument follows keyword argument
# SyntaxError：位置论元跟随关键词论元

user_info("小强", 11, gender="女")
# 位置参数要注意，一一对应
# user_info(11, "小强", gender="女")


# 回忆
print("你好", end="\t")  # 位置参数在前，关键字参数在后


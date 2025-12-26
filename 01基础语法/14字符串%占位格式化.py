"""
演示使用%占位的方式对字符串进行格式化（拼接）
"""

name = "周杰轮"
age = 11
height = 172.55

# 传统拼接
message = "我是" + name + "，今年" + str(age) + "岁，身高（cm）：" + str(height)
print(message)

# %占位符
message2 = "我是%s" % name    # 将name的值 填入 %s 所在的位置
print(message2)

# %s 占位，但是提供数字类型，则会自动转为字符串
message3 = "我是%s，今年%s岁，身高（cm）：%s" % (name, age, height)
print(message3)

# %s
# %5d    占位符是5个宽度的数字
# %.1f   占位符是小数点后1位，精度控制四舍五入
message4 = "我是%s，今年%5d岁，身高（cm）：%.1f" % (name, age, height)
print(message4)

# %s 占位符是字符串
# %d 占位符是数字
# %f 占位符是浮点数（默认精度位小数点后六位）
message5 = "我是%s，今年%d岁，身高（cm）：%f" % (name, age, height)
print(message5)




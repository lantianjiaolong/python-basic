
print("程序员", "666")    # 不使用加号拼接，会有空格隔开字符串

# 在Python +号 用于数字是数学计算，用于字符串就是2个字符串拼接在一起
print("程序员" + "666")
name = "周杰轮"
age = 11
height = 172.55
# 组装信息到info变量中，信息格式是：我是xxx，今年xxx岁，身高xxx厘米
# info = "我是" + name + "，今年" + age + "岁，身高" + height + "厘米"
# TypeError: can only concatenate str (not "int") to str
info = "我是" + name + "，今年" + str(age) + "岁，身高" + str(height) + "厘米"
print(info)

# 字符串乘以数字，可以做到将字符串复制多少份前后拼接到一起
print("-"*50)





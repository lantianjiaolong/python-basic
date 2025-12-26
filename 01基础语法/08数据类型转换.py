
"""
数据类型的转换
"""

# 数字转字符串
t1 = str(123)
# print(t1)
print(type(t1))
t2 = str(12.34)
print(type(t2))

# 整数和浮点数互转
print(float(123))       # 整数转浮点数，一切正常不会丢失精度
print(int(123.45))      # 浮点数转整数，会丢失小数精度

# 字符串转数字
t3 = int("123")
t4 = float("123.65")
print(type(t3))
print(type(t4))

# 错误示例
# print(int("haha123"))
# print(float("haha123"))
# ValueError: invalid literal for int() with base 10: 'haha123'
# ValueError：int（） 以 10 为底的无效字面值：“haha123”


# print("123"+1)
# TypeError: can only concatenate str (not "int") to str
# TypeError：只能将str（非“int”）与str


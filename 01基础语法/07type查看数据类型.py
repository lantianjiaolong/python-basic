"""
通过type语句查看字面量和变量的数据类型是什么
"""

# 语法： type(被查看的)    被查看的可以是：字面量，变量
# 执行顺序： 1. 先执行type(666)得到结果  2. 将结果通过print显示在屏幕上
print(type(666))                 # <class 'int'>
print(type(12.345))              # <class 'float'>
print(type("Hello World"))       # <class 'str'>

print("--------------------")
# 将类型信息记录到变量中
# 执行顺序： 1. 先执行type(666)得到结果  2. 将结果赋值给左侧的变量int_type
int_type = type(666)
float_type = type(12.345)
str_type = type("Hello World")
print(int_type)
print(float_type)
print(str_type)

print("--------------------")
# type查看变量的类型
name = "周杰轮"
age = 11
height = 172.55
print(type(name))
print(type(age))
print(type(height))



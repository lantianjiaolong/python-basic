
print("5 + 2 =", 5 + 2)    # 应用加法
print("5 - 2 =", 5 - 2)    # 应用减法
print("5 * 2 =", 5 * 2)    # 应用乘法
print("5 / 2 =", 5 / 2)    # 应用除法
print("5 // 2 =", 5 // 2)    # 应用取整除
print("5 % 2 =", 5 % 2)    # 应用取余
print("5 ** 2 =", 5 ** 2)    # 应用乘方（指数 · 幂）



age = 10
# 赋值运算符（=），表示将右侧的结果提供给左侧变量
# 即执行上：先执行右侧得到结果，再赋值给左侧变量
age = age + 5
print(age)


print("----------------------")
# 复合运算符   基础架构： ?=
# a ?= b   表示    a = a?b
# ? 可以是任何的数学运算符，如：+ - * / % // **
num = 10
num += 1         # 等于 num = num + 1      11
print(num)
num -= 1         # 等于 num = num - 1      10

num *= 2         # num = num * 2          20
print(num)

num /= 2         # num = num / 2          10.0
print(num)

num //= 2        # num = num // 2         5
print(num)

num **= 2        # num = num ** 2         25
print(num)

num %= 4         # num = num % 4          1
print(num)


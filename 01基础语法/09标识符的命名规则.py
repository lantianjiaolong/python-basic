

# 标识符命名规则 -- 内容限定
# 限定内容：中英文、数字和下划线，数字不开头
# 错误写法：数字不可以开头
# 1age = 10
# 语法错误：十进制文字无效  SyntaxError: invalid decimal literal

# 错误写法，不可以出现不允许的内容，不能出现除了下划线之外的任何符号
# age& = 10
# 错误写法，不可以出现不允许的内容
# age-2 = 10

# 下面是正确示范
age = 10
age1 = 10
age_1 = 10
_age = 10
年龄 = 10      # 中文是支持的，但不推荐用
print(年龄)


print("-------------------")
# 标识符命名规则 -- 大小写敏感
Age = 100
age = 1000
print(Age)
print(age)


print("-------------------")
# 标识符命名规则 -- 关键字限定
# SyntaxError: cannot assign to False
# False = 100   # SyntaxError：无法赋值为 False
# SyntaxError: invalid syntax
# def = 100     # 语法错误：语法无效
false = 100
print(false)    # 这个是可以的，因为关键字是False，大小写不一样
# 但是这种投机耍滑的方式不推荐



# 字符串的下标操作，支持下标正向反向都支持
s = "helloworld"

print(s[7])
print(s[-6])

# 字符串的修改（不可改）
# s[-6] = "b"   # 这是修改字符串的值
# TypeError: 'str' object does not support item assignment
# TypeError：“str” 对象不支持 item assignment

s = "abc"    # 这是重新赋值变量


# index 查找元素在容器内的下标，找到返回下标，找不到报错
s = "helloworld"
print(s.index('ll'))


# replace(old_str, new_str)
# 将字符串内的指定字符，替换为新的
# 字符串本身无法修改，所以replace函数是```返回```一个新的修改后的字符串
# 并没有对原有字符串做出修改
s = "周杰轮|王力鸿|刘德滑"
s2 = s.replace("|", ",")
print("old：", s)
print("new：", s2)


# split(分隔符) 可以按指定分隔符，将字符串分隔出多份，存入一个新list内
s = "周杰轮|王力鸿|刘德滑"
s3 = s.split("|")
print("字符串本身：", s)
print("分隔后：", s3, type(s3))


# strip()   去除字符串的前后空格和回车符
# 原有字符串不会被修改，而是返回一个新的
s = "  \nhello world\n  "
s4 = s.strip()
print(s4)


# strip(字符串)    去除字符串中前后指定的字符
s = "|||hello world|||"
s5 = s.strip("|")
print(s5)
s6 = s.replace("|", "")
print(s6)


# 统计字符串有多少个a
# count()   统计字符串内有多少个指定的子串
s = "itcast a a a a a a a"
num = s.count("a")
print(num)


# 统计字符串长度
# len(字符串)
s = "helloworld"
num = len(s)
print(num)


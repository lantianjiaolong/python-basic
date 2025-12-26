

lst = ["aa", "bb", 3, 5, 6]
# 取出来 "b", 3
print(lst[1:3])

# 取出来 5, 3, "bb"
print(lst[-2:-5:-1])


t = (1, 3, 5, 7, 9, 11, 13, 15, 17)
# 取出来 3, 7
print(t[1:4:2])
# 取出来 15, 9, 3
print(t[-2:0:-3])


name = "python and java"
# 反转字符串
print(name[::-1])
# j d a n
print(name[-4:4:-2])
# 取出and
print(name[7:10])    # 步长不写默认为1


"""
序列都可以切片（序列就是有下标的）
- 字符串
- 元组
- 列表
"""



"""
符号：{}
类型名：set
"""

# 字面量
{1, 3, 5, "哈哈", True, 3, 5}

# 变量
set1 = {1, 3, 5, "哈哈", True, 3, 5}  # 去重

# 空集合
set2 = set()

print(set1, type(set1))
print(set2, type(set2))

# 去重且无序
set3 = {"bbb", "bbb", "aaa", "ccc"}
print(set3)

# 下标访问，无法使用
# print(set3[2])
# TypeError: 'set' object is not subscriptable
# TypeError：“set”对象不可下标


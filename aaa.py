"""
实现一个函数，接收3个数字的传入，通过return返回最小的那个数字
"""


def find_min(x, y, z):
    min = None   # 声明一个min变量用来记录最小值
    if x < y:
        min = x
    else:
        min = y

    if z < min:
        min = z

    return min


print(find_min(3, 5, 2))

d = {"周杰轮": 55, "林军杰": 66, "王力鸿": 77, "蔡依临": 88}
v = d.pop("蔡依临")
print(d, v)

for k in d.keys():
    print(k)
for k in d:
    print(k)
for k in list(d):
    print(k)

# 遍历字典全部值
for k in d:
    print(f"{k}: {d[k]}")

# 返回的是 (k, v)
for k, v in d.items():
    print(f"{k}: {v}")

# list().extend()

#
a, b, c = 1, 2, 3
print(a, b, c)

def func():
    # 实际返回(1, 2, 3)
    return 1, 2, 3

a, b, c = func()





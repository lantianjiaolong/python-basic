"""
文件操作3大步：
1. 打开
2. 读或写
3. 关闭
"""
import time

"""f 是 file-object 即文件对象的缩写"""
# 相对路径写法，在文件所在的文件夹内寻找
f1 = open("./hi.txt", "r", encoding="utf-8")
# FileNotFoundError: [Errno 2] No such file or directory: './hi.txt'
# FileNotFoundError： [Errno 2] 没有这样的文件或目录：“.hi.txt”

# 绝对路径写法(系统根目录或盘符)，在指定的路径中寻找
# f2 = open("D:/hi.txt", "r", encoding="utf-8")

# read([num])
# content = f1.read()     # 读取全部
# print(content)

# content = f1.read(3)    # 仅读取3个长度
# print(content)


# readlines
# lst = f1.readlines()      # 全部读取，加入列表中，每一行是列表中的一个元素
# print(lst)
# print(type(lst))
# for line in f1.readlines():
#     # readlines每一行的换行\n不会清除
#     line = line.strip()     # 去除首尾的空格和换行符
#     print(line)


# readline  一次读取一行  \n不会被去掉
print(f1.readline().strip())
print(f1.readline().strip())
# print(f1.readline())
# print(f1.readline())
# print(f1.readline())

# time.sleep(10000)
# 此时资源管理器中点击文件，文件无法操作，文件无法关闭
# while True:
#     pass    # pass 代表此处没代码

# close
f1.close()

# while True:
#     pass
#


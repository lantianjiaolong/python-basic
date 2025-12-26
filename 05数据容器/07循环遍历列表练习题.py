"""
定义一个列表，内容是：[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

-   遍历列表，取出列表内的偶数，并存入一个新的列表对象中
-   使用while循环和for循环各操作一次
提示：

-   通过if判断来确认偶数
-   通过列表的append方法，来增加元素
"""

lst1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
lst2 = []       # 空的列表

index = 0
while index < len(lst1):
    if lst1[index] % 2 == 0:
        lst2.append(lst1[index])
    index += 1
print(f"while：从列表{lst1}取出偶数，得到新列表：{lst2}")


# 清理lst2
lst2.clear()
for i in lst1:
    if i % 2 == 0:
        lst2.append(i)

print(f"for：从列表{lst1}取出偶数，得到新列表：{lst2}")



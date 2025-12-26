"""
定义一个数字变量num，内容随意
并使用range()语句，获取从1到num的序列，使用for循环遍历它。
在遍历的过程中，统计有多少偶数出现

提示：
1.   序列可以使用：range(1, num)得到
2.   偶数通过if来判断，判断数字余2是否为0即可
"""

num = int(input("请输入一个数字："))
even = 0
for i in range(1, num):
    if i % 2 == 0:
        even += 1

print(f"1到{num}之间有{even}个偶数")



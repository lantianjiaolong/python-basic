"""
设置一个范围1-100的随机整数变量，通过while循环，配合input语句，判断输入的数字是否等于随机数
-   无限次机会，直到猜中为止
-   每一次猜不中，会提示大了或小了
-   猜完数字后，提示猜了几次

-   提示：
-   无限次机会，终止条件不适合用数字累加来判断
    -   可以考虑布尔类型本身（True or False）
-   需要提示几次猜中，就需要提供数字累加功能

-   随机数可以使用：import random
"""

import random
random_num = random.randint(1, 100)
count = 1
flag = True   # 控制因子

while flag:
    num = int(input("第%d次输入猜测的数字：" % count))
    if num == random_num:
        print("恭喜，第%d次就猜中了" % count)
        flag = False   # 猜对了，就更新控制因子，结束循环
        # break
    else:
        if num > random_num:
            print("你猜大了")
        else:
            print("你猜小了")

        count += 1   # 猜错了，就更新次数


"""
案例需求：
    定义一个数字（1~10，随机产生），通过3次判断来猜出来数字

案例要求：
1.   数字随机产生，范围1-10
2.   有3次机会猜测数字，通过3层嵌套判断实现
3.   每次猜不中，会提示大了或小了
"""

"""
num = input(第一次猜)
if num == random_num:
    猜中
else:
    if num > random_num:
        大了
    else:
        小了
        
    num = input(第二次猜)
    if num == random_num:
        猜中
    else:
        if num > random_num:
            大了
        else:
            小了
            
        num = input(第三次猜)
        ......
        ......
"""

import random
random_num = random.randint(1, 10)

# 第一次要求用户猜数字
num = int(input("第一次输入猜测数字："))

if num == random_num:
    print("你真棒一次就猜对了")
else:
    if num > random_num:
        print("你猜大了")
    else:
        print("你猜小了")

    num = int(input("第二次输入猜测数字："))

    if num == random_num:
        print("真棒，第二次猜对了")
    else:
        if num > random_num:
            print("你猜大了")
        else:
            print("你猜小了")

        num = int(input("第三次输入猜测数字："))

        if num == random_num:
            print("你最后猜对了")
        else:
            print("机会用完，全部猜错")


"""
公司要发礼物，条件是：
1. 必须是大于等于18岁小于30岁的成年人
2. 同时入职时间需满足大于两年，或者级别大于3才可领取
"""

age = int(input("请输入年龄"))
year = int(input("入职时间? "))
level = int(input("级别? "))

# 方案一：
if age >= 18:
    if age < 30:
        if year >= 2:
            print("入职时间满2年，发礼物")
        elif level > 3:
            print("级别大于3，发礼物")
        else:
            print("级别和入职时间都不满足，无礼物")
    else:
        print("虽然成年但年龄超标，无礼物")
else:
    print("未成年不可以领取礼物")


# 方案二：
# if age >= 18:
#     if age < 30:
#         if year > 2:
#             print("小于30岁的成年人且入职时间超过2年，满足条件，可以领取")
#         else:
#             print("Sorry，年龄符合，但入职时间不足")
#     elif level > 3:   # 逻辑问题，入职时间不符合的话无法进入级别判断
#         print("级别大于3的成年人可直接领取礼物")
#     else:
#         print("你的年龄过大或级别小于等于3，不可领取")
# else:
#     print("Sorry，未成年不可领取礼物")
#

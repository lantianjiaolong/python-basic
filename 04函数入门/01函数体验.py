
# 体验Python内置的len函数
# name = "helloworld"
# print(f"{name}的长度是：{len(name)}")
# name = "itcast"
# print(f"{name}的长度是：{len(name)}")
# name = "lalalalalalalala"
# print(f"{name}的长度是：{len(name)}")

"""自制一个函数，统计长度"""
# 1. 提前写好的   2. 重复利用   3. 特定需求（求长度）
# def 定义函数
def my_len(data):
    lenght = 0
    for i in data:
        lenght += 1

    return lenght
    # print(f"{data}的长度是：{lenght}")

# 调用函数
name = "helloworld"
print(f"{name}的长度是：{my_len(name)}")

info = "我爱学习学习使我快乐"
print(f"{info}的长度是：{my_len(info)}")

message = "今天要下大台风"
print(f"{message}的长度是：{my_len(message)}")


# 统计字符串的长度，代码复用，臃肿
# name = "helloworld"
# lenght = 0
# for i in name:
#     lenght += 1
# print(f"{name}的长度是：{lenght}")
#
# info = "我爱学习学习使我快乐"
# lenght = 0
# for i in info:
#     lenght += 1
# print(f"{info}的长度是：{lenght}")
#
# message = "今天要下大台风"
# lenght = 0
# for i in message:
#     lenght += 1
# print(f"{message}的长度是：{lenght}")


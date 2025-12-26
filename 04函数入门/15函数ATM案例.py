"""
-   定义一个全局变量：money，用来记录银行卡余额（默认5000000）
-   定义一个全局变量：name，用来记录客户姓名（启动程序时输入）
-   定义如下的函数：
    -   查询余额函数
    -   存款函数
    -   取款函数
    -   主菜单函数
-   要求：
-   程序启动后要求输入客户姓名
-   查询余额、存款、取款后都会返回主菜单
-   存款、取款后，都应显示一下当前余额
-   客户选择退出或输入错误，程序会退出，否则一直运行
"""

print("欢迎来到XXXATM。")
name = input("请输入你的姓名：")
money = 5000000      # 初始余额


def menu():
    """
    ATM案例的主菜单函数，提示用户做输入，并返回用户输入的数字
    :return: 用户输入的数字
    """
    print("--------------------主菜单--------------------")
    print(f"{name}，你好，欢迎来到XXXATM，请选择操作：")
    print(f"查询余额\t[输入1]")
    print(f"存款\t\t[输入2]")
    print(f"取款\t\t[输入3]")
    print(f"退出\t\t[输入4]")
    return int(input("请输入你的选择："))


def query_money(title):
    """
    查询用户银行余额
    :return: None
    """
    if title:       # 传入True打印下面的内容
        print("--------------------查询余额--------------------")
    print(f"{name}，你好，你的余额剩余：{money}元")


def save_money():
    """
    向用户余额存钱
    :return: None
    """
    global money
    print("--------------------存款--------------------")
    num = int(input(f"{name}，你要存款多少元："))
    money += num        # 修改全局变量的值
    print(f"{name}，你好，你存款{num}元成功")
    query_money(False)       # 调用query_money函数查询余额


def take_money():
    """
    用户取钱并显示余额
    :return: None
    """
    global money
    print("--------------------取款--------------------")
    num = int(input(f"{name}，你要取款多少元："))
    if num <= money:    # 余额满足取款
        money -= num
        print(f"{name}，你好，你取款{num}元成功")
        query_money(False)
    else:               # 余额不足取款
        print(f"{name}，你好，你的余额不足{num}元")
        query_money(False)   # 调用query_money函数查询余额


while True:
    # 主菜单 得到用户输入的数字
    input_num = menu()
    # print(f"输入数字：{input_num}")
    # 基于用户输入数字来决定要做什么操作
    if input_num == 1:
        query_money(True)
    elif input_num == 2:
        save_money()
    elif input_num == 3:
        take_money()
    else:
        print("欢迎下次光临，再见！")
        break


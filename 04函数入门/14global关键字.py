




money = 10000


def query_money():      # 查询余额
    print(f"高先生你好，你的余额：{money}元")


def take_money():       # 取款
    global money
    money -= 1000
    print(f"你要取钱，现在余额有{money}")


query_money()
take_money()

print(f"真实余额：{money}")
"""
定义变量：
-   money：记录余额（数字）
-   name：记录姓名（字符串）
-   salary：薪资（数字，2位小数点）

通过print语句输出：
我是xxx，钱包有xxx元，但是今天发放了工资xxx元，目前钱包有xxx元。

上述4个xxx请以变量代替，以字符串格式化的形式完成print输出
"""

money = 1000
name = "林军杰"
salary = 18000.25

message = "我是%s，钱包有%d元，今天发工资%f元，目前有%f元" % (name, money, salary, money+salary)
print(message)


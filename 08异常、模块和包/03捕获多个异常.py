
# 可以捕获多个异常，但是无法同时区分
# try:
#     # 1 / 0   # 有异常了，异常是： division by zero
#     open("asd", "r")  # 有异常了，异常是： [Errno 2] No such file or directory: 'asd'
# except (ZeroDivisionError, FileNotFoundError) as e:
#     print("有异常了，异常是：", e)


# 同时捕获多个异常并进行区分
try:
    d = {}
    print(d['haha'])
    # 1 / 0
    # open("asd", "r")
except FileNotFoundError as e:
    print("文件没找到", e)
except ZeroDivisionError as e:
    print("除以0异常", e)
except KeyError as e:
    print("字典没这个key")



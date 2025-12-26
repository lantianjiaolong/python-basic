

def func02():
    print("02start")
    # 1 / 0
    open("asd", "r")
    print("02end")


def func01():
    print("01start")
    func02()
    print("01end")


def main():
    func01()


try:
    main()
except Exception as e:
    print("有异常：", e)
else:
    print("一切正常")
finally:
    print("有没有问题，我都执行")

# def main():
#     try:
#         func01()
#     except Exception as e:
#         print(e)

# main()


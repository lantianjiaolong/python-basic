"""
如果抓住异常了，则处理
如果没有异常呢？也可以处理
"""

try:
    # 1/0
    print(1)
except Exception as e:
    print("有问题了，", e)
else:
    print("一切正常")


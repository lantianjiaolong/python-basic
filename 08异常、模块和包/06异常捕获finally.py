"""
有异常了，应该怎么处理，用except抓
没有异常应该怎么处理   用else
不管有没有异常，必做的事情  finally
"""

try:
    # 1/0
    1+1
except Exception as e:
    print("有问题：", e)
else:
    print("一切正常")
finally:
    print("有没有问题，我都执行")

# open("asd", "r")
# FileNotFoundError
# Exception

"""
```python
try:
	可能有异常的代码
except 异常类型 as 变量:
	出现异常的处理代码
except 异常类型 as 变量:
	出现异常的处理代码
......
except 异常类型 as 变量:
	出现异常的处理代码
else:
	没有异常的处理代码
finally:
	有没有异常都会执行的代码
	
```

-  `try` 只有在try内部的代码，才会被捕获异常
-  `except` 是匹配机制，用来匹配特定异常
	- 特殊异常类型：`Exception` 所有异常的父类（顶级异常），任何异常都可以用 `Exception` 抓住
-  `else（可选）`，没有异常的时候，会进入else的语句段
-  `finally（可选）`，有没有异常，都会执行的
"""


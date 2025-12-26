

t1 = (1, 2, 3, 4, 5)

# index查找 和list的一模一样
print(t1.index(3))
# print(t1.index(7))   # ValueError: tuple.index(x): x not in tuple


t1 = ("itcast", "python", "python", "python", "java")
print(t1.count("python"))
print(t1.count("1"))


print(len(t1))

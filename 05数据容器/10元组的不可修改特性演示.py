


t1 = (1, 2, 3)
# 报错：TypeError: 'tuple' object does not support item assignment
# TypeError：“tuple”对象不支持项项赋值
# t1[0] = 5

# 报错：AttributeError: 'tuple' object has no attribute 'append'
# AttributeError：“元组”对象没有属性“附加”
# t1.append(4)


# 可以修改元组内部list的内部值
t2 = (1, 2, [6, 7, 8])
t2[2][2] = 80       # 这是对元组内的list的某个元素进行重新赋值
t2[2].append(100)
t2[2].insert(1, 60)
t2[2].extend([90, 110, 120])
t2[2].remove(6)
t2[2].pop(1)

print(t2)
# 这是对元组元素的重新赋值为新list，不支持
# t2[2] = [1, 2, 3]


# 遍历元组
t3 = (1, 2, 3)
for i in t3:
    print(i)

    


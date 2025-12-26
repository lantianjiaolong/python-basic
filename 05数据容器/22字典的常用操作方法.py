
student_info = {
    "周杰轮": {"语文": 99, "数学": 88, "英语": 22},
    "林军杰": {"语文": 88, "数学": 66, "英语": 21},
    "王力鸿": {"语文": 66, "数学": 11, "英语": 33}
}

# 新增元素
student_info["刘德滑"] = {"语文": 66, "数学": 78, "英语": 62}
print(student_info)


# 更新元素
student_info["王力鸿"] = {"语文": 99, "数学": 98, "英语": 66}
print(student_info)
# 更新和新增语法一致，当key不存在新增，当key存在则更新


# 删除某个key，并将其对应的value作为返回值提供
liudehua = student_info.pop("刘德滑")
print(student_info, liudehua)


# 清空
student_info.clear()
print(student_info)
student_info = {"a": 1, "b": 2}
student_info = {}   # 方法2
print(student_info)


print("-"*20)
student_info = {
    "周杰轮": {"语文": 99, "数学": 88, "英语": 22},
    "林军杰": {"语文": 88, "数学": 66, "英语": 21},
    "王力鸿": {"语文": 66, "数学": 11, "英语": 33}
}
# 得到全部的key
print(student_info.keys())  # 结果：dict_keys(['周杰轮', '林军杰', '王力鸿'])
# 字典.keys 的结果可以被遍历


# 遍历字典方式1，可读性好
for key in student_info.keys():
    print(f"{key}: {student_info[key]}")

# 遍历字典方式2
# 直接对字典做 for x in 字典，得到的就是key
for key in student_info:
    print(f"{key}: {student_info[key]}")


# 得到字典长度（有多少个键值对）
print(len(student_info))



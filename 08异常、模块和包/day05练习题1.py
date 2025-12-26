"""
开发一个随机学生点名系统，随机点名60名学生，名字不重复
将学生信息写入文件中
"""

import random


names = ["张三", "李四", "王五", "赵六", "孙七",
         "周八", "吴九", "郑十", "王十一", "王十二",
         "王十三", "王十四", "王十五", "王十六",
         "王十七", "王十八", "王十九", "王二十"]
genders = ["男", "女", "男", "男", "女"]
cities = ["北京", "上海", "深圳", "深圳", "深圳", "广州", "杭州", "杭州", "珠海"]


def generate_line(id):
    """
    生成一条随机数据
    :param id:
    :return: 数据字符串
    """
    random_name_index = random.randint(0, len(names)-1)
    # 随机抽取的姓名
    name = names[random_name_index]
    age = random.randint(10, 35)
    height = random.randint(160, 190)
    weight = random.randint(70, 120)
    gender = genders[random.randint(0, len(genders)-1)]
    city = cities[random.randint(0, len(cities)-1)]

    line = f"{id},{name},{age},{height},{weight},{gender},{city}"
    return line


# open
f = open("data.csv", "w", encoding="utf-8")
f.write("id, \tname, \tage, \theight, \tweight, \tgender, \tcity\n")
for id in range(1, 10001):
    line = generate_line(id)
    line = line.replace(",", ",\t\t")
    f.write(line)
    f.write("\n")   # 记得写换行

# close
f.close()

"""
写出的文件，可以称之为：csv（固定分隔符文件）
1,张三,11
2,王五,22
...
...
"""


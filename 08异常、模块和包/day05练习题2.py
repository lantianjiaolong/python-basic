


















age = None
height = None
weight = None
age_level_d = {}
height_level_d = {}
bmi_level_d = {}








def func():
    age = 19
    height = 170
    weight = 100


    # 需求1
    if age >= 10 and age < 18:
        age_level_d["l1"] += 1
    elif age >= 18 and age < 26:
        age_level_d["l2"] += 1
    else:
        age_level_d["l3"] += 1

    # 需求2
    if height <= 170:
        height_level_d["l1"] += 1
    else:
        height_level_d["l2"] += 1

    # 需求3
    bmi = weight / ((height / 100) ** 2)
    if bmi <= 28:
        bmi_level_d["l1"] += 1
    else:
        bmi_level_d["l2"] += 1

# 结果输出
print(f"10~18岁人数：{age_level_d['l1']}、"
      f"18~26岁人数：{age_level_d['l2']}、"
      f"26~35岁人数：{age_level_d['l3']}")
print(f"身高小于等于1米7的人数：{height_level_d['l1']}、高于1米7的人数：{height_level_d['l2']}")
print(f"BMI小于等于28人数：{bmi_level_d['l1']}、大于28人数：{bmi_level_d['l2']}")


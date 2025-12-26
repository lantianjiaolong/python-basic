
# 通用操作：遍历：略
# 通用操作：求元素个数：len(数据容器)  略


l_list = [1, 3, 5, 7, 9]
t_tuple = (1, 3, 5, 7, 9)
s_str = "helloworld"
s_set = {1, 3, 5, 7, 9}
d_dict = {"1": 11, "2": 22, "3": 33}

# 找出最大值
print(f"{l_list}, max: {max(l_list)}")
print(f"{t_tuple}, max: {max(t_tuple)}")
print(f"{s_str}, max: {max(s_str)}")
print(f"{s_set}, max: {max(s_set)}")
print(f"{d_dict}, max: {max(d_dict)}")      # 字典找最大key

print("-"*40)
# 找出最小值
print(f"{l_list}, min: {min(l_list)}")
print(f"{t_tuple}, min: {min(t_tuple)}")
print(f"{s_str}, min: {min(s_str)}")
print(f"{s_set}, min: {min(s_set)}")
print(f"{d_dict}, min: {min(d_dict)}")      # 字典找最小key

print("-"*40)
# 转列表
print(f"{t_tuple}, 转list: {list(t_tuple)}")
print(f"{s_str}, 转list: {list(s_str)}")
print(f"{s_set}, 转list: {list(s_set)}")
print(f"{d_dict}, 转list: {list(d_dict)}")     # 仅key转list

print("-"*40)
# 转元组
print(f"{l_list}, 转tuple: {tuple(l_list)}")
# print(f"{t_tuple}, 转tuple: {tuple(t_tuple)}")
print(f"{s_str}, 转tuple: {tuple(s_str)}")
print(f"{s_set}, 转tuple: {tuple(s_set)}")
print(f"{d_dict}, 转tuple: {tuple(d_dict)}")     # 仅key转tuple

print("-"*40)
# 转字符串（相当于在容器两端加上的引号）
print(f"{l_list}, 转str: {str(l_list)}")
print(f"{t_tuple}, 转str: {str(t_tuple)}")
# print(f"{s_str}, 转str: {str(s_str)}")
print(f"{s_set}, 转str: {str(s_set)}")
print(f"{d_dict}, 转str: {str(d_dict)}")     # 字典整体转字符串

print("-"*40)
# 转集合
print(f"{l_list}, 转set: {set(l_list)}")
print(f"{t_tuple}, 转set: {set(t_tuple)}")
print(f"{s_str}, 转set: {set(s_str)}")       # 去重会丢失重复字符 l 和 o
# print(f"{s_set}, 转set: {set(s_set)}")
print(f"{d_dict}, 转set: {set(d_dict)}")     # 字典仅key转set

print("-"*40)
# 转字典(无法转换)
# TypeError: cannot convert dictionary update sequence element #0 to a sequence
# TypeError：无法将词典更新序列元素0转换为序列
# print(f"{l_list}, 转dict: {dict(l_list)}")
# print(f"{t_tuple}, 转dict: {dict(t_tuple)}")
# print(f"{s_str}, 转dict: {dict(s_str)}")
# print(f"{s_set}, 转dict: {dict(s_set)}")
# print(f"{d_dict}, 转dict: {dict(d_dict)}")


"""排序"""
l_list = [1, 3, 5, 7, 9]
t_tuple = (1, 3, 5, 7, 9)
s_str = "helloworld"
s_set = {1, 3, 5, 7, 9}
d_dict = {"1": 11, "2": 22, "3": 33}

print("-"*40)
# 正向排序(升序)
print(f"{l_list}，排序后：{sorted(l_list)}")     # 转为list
print(f"{t_tuple}，排序后：{sorted(t_tuple)}")   # 转为list
print(f"{s_str}，排序后：{sorted(s_str)}")       # 转为list
print(f"{s_set}，排序后：{sorted(s_set)}")       # 转为list
print(f"{d_dict}，排序后：{sorted(d_dict)}")     # 仅key排序并且仅剩余key转为list


print("-"*40)
# 反向排序(降序)  reverse=True,   reverse可以不写，不写默认是False
print(f"{l_list}，排序后（reverse=True）：{sorted(l_list, reverse=True)}")     # 转为list
print(f"{t_tuple}，排序后（reverse=True）：{sorted(t_tuple, reverse=True)}")   # 转为list
print(f"{s_str}，排序后（reverse=True）：{sorted(s_str, reverse=True)}")       # 转为list
print(f"{s_set}，排序后（reverse=True）：{sorted(s_set, reverse=True)}")       # 转为list
print(f"{d_dict}，排序后（reverse=True）：{sorted(d_dict, reverse=True)}")     # 仅key排序并且仅剩余key转为list



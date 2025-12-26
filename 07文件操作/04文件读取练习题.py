
num = 0
# 1. 打开文件
f = open("hello.txt", "r", encoding="utf-8")

for line in f.readlines():
    line = line.strip()
    # if "itheima" in line:   # 从每一行中查找，找到就加一
    #     num += 1
    # line = line.split(" ")  # 分隔空格并加入列表中
    # print(line)
    for word in line.split(" "):
        # print(word)
        if "itheima" == word:   # 依次取出每一个元素并进行比较
            num += 1
    # print(line)

# 关闭文件
f.close()

print(f"文件内有{num}个itheima")


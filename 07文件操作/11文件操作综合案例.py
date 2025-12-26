
# 复制    读 -> 内容 -> 写
fr = open("bill.txt", "r", encoding="utf-8")
fw = open("bill1.txt.bak", "w", encoding="utf-8")

for line in fr.readlines():
    # 处理\n
    line = line.strip()

    if "测试" == line.split(",")[4]:
        continue

    fw.write(line+"\n")

fr.close()
fw.close()


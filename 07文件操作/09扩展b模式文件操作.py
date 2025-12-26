"""
文件操作模式：
- r 只读
- w 覆盖写
- a 追加写
- b 二进制处理

只有文本文件可以 r w a
非文本文件必须带有b，以二进制模式处理（读取01操作）
"""

# 将 D盘的 测试.mp4 文件复制到项目目录

# 打开
fr = open("D:/测试.mp4", "rb")    # 二进制读取
fw = open("./测试.mkv", "wb")     # 二进制写入

content = fr.read()
print(content)
fw.write(content)

# close
fr.close()
fw.close()








# open
f = open("word.txt", "w", encoding="utf-8")

f.write("哈哈哈哈哈")
f.flush()
# while True:
#     # pass
#     input()
#     break

# input()     # 阻塞，按回车键结束阻塞，从缓冲区写入硬盘

# close  close之前会自动flush
f.close()


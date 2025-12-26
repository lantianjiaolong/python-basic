
import time

s = time.time()   # 开始时间
f = open("test.txt", "w", encoding="utf-8")

for i in range(1000000):
    f.write(str(i) + "\n")
    f.flush()       # 带这句话性能急剧下降，安全性急剧上升
    # if i % 100000 == 0:
    #     print(i)

f.close()
end = time.time()   # 结束时间
print(end - s)      # 使用了多长时间

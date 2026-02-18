for i in range(5):
    print(f"for 循环:{i}")

for i in range(1,6):
    print(f"指定范围:{i}")

for i in range(0,10,2):
    print(f"步长为 2 的范围:{i}")

fruits = ["apple","banana","orange"]
for fruit in fruits:
    print(f"当前水果:{fruit}") 

for index,fruit in enumerate(fruits):
    print(f"索引：{index},当前水果:{fruit}")

count = 0
while count < 5:
    print(f"while 循环:{count}")
    count += 1

for i in range(1,6):
    if i % 3 == 0:
        continue
    print(f"continue 示例:{i}")

for i in range(1,6):
    if i % 4 == 0:
        break
    print(f"break 示例：{i}")

for i in range (3):
    for j in range(3):
        print(f"嵌套循环：i={i},j={j}")
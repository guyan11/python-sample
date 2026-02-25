# 1.基本用法
s = "abcdefg"
# 'abc',从索引 0 到 2 (不含 3)
print(s[0:3])
# 'cde'
print(s[2:5])
# 'abcd'
print(s[:4])
# defg''
print(s[3:])
# abcdefg
print(s[:])

#  2.带步长的切片
s = "abcdefg"
# aceg
print(s[0:7:2])
# aceg
print(s[::2])
# bdf 从索引 1 开始每隔 2 个
print(s[1::2])

# 3.负索引切片
s = "abcdefg"
# 倒数第三个开始取，一直到最后，'efg'
print(s[-3:])
# 倒数第4 个开始取，一直到倒数第一个，不包含，'def'
print(s[-4:-1])
# 从 0 开始取，一直取到倒数第2个，不包含,'abcde'
print(s[:-2])

# 4.反向切片
s = "abcdefg"
# 倒着取，gfedcba
print(s[::-1])
#倒着取，从倒数第二取到倒数第5，'fed'
print(s[5:2:-1])

# 5.列表切片（同样的规则）
nums = [10,20,30,40,50,60]
# [20,30,40]
print(nums[1:4])
# [10,20,30]
print(nums[:3])
# [40,50,60]
print(nums[-3:])
# [10,30,50]
print(nums[::2])
# [60,50,40,30,20,10]
print(nums[::-1])

# 切片赋值
nums = [1,2,3,4,5]
# 用两个元素替换索引 1~3 的三个元素
nums[1:4] = [20,30]
# [1, 20, 30, 5]
print(nums)

# 在索引 1 位置插入两个元素
nums[1:1] = [100,200]
# [1, 100, 200, 20, 30, 5]
print(nums)

# 删除索引 2~4 的元素
nums[2:5] = []
# [1, 100, 5]
print(nums)


def trim(s):
    # 找到第一个不是空格的下标
    start = 0
    while start < len(s) and s[start] == ' ':
        start += 1
    # 找到最后一个不是空格的下标的“后一个位置”
    end = len(s)
    while end > start and s[end - 1] == ' ':
        end -= 1
    return s[start:end]

# 测试:
if trim('hello  ') != 'hello':
    print('测试失败!')
elif trim('  hello') != 'hello':
    print('测试失败!')
elif trim('  hello  ') != 'hello':
    print('测试失败!')
elif trim('  hello  world  ') != 'hello  world':
    print('测试失败!')
elif trim('') != '':
    print('测试失败!')
elif trim('    ') != '':
    print('测试失败!')
else:
    print('测试成功!')
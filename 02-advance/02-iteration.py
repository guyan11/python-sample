nums = [10,20,30]

for n in nums:
    print(n)

d = {"name":"Tom","age":18}

# 只迭代 key
for key in d:
    print(key)

# 只迭代 key 和 value
for key,value in d.items():
    print(key,"=>",value)

for i in range(5):
    print(i)
print("---------")
for i in range(1,6):
    print(i)
print("---------")
# 使用 enumerate()同时拿索引和元素
names = ["Tom","Jerry","Spike"]

for index,name in enumerate(names):
    print(index,name)
print("---------")
nums = [1,2,3]
it = iter(nums)
print(next(it))
print(next(it))
print(next(it))
print("---------")
def findMinAndMax(L):
    if len(L) == 0:
        return (None, None)
    min = L[0]
    max = L[0]

    for i in L[1:]:
        if min > i:
            min = i
        if max < i:
            max = i
    return (min, max)

# 测试
if findMinAndMax([]) != (None, None):
    print('测试失败!')
elif findMinAndMax([7]) != (7, 7):
    print('测试失败!')
elif findMinAndMax([7, 1]) != (1, 7):
    print('测试失败!')
elif findMinAndMax([7, 1, 3, 9, 5]) != (1, 9):
    print('测试失败!')
else:
    print('测试成功!')
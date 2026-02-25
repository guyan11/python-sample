classMates = ['Michael', 'Bob', 'Tracy']
print("classMates：",classMates)
print("classMates的长度是:",len(classMates))
print("classMates 的第一个元素:",classMates[0])

# 不存在的元素，会报 list index out of range 的错误。
# print("classMates 报错",classMates[3])

classMates.append('Adam')
print("classMates 追加元素后：",classMates)

classMates.insert(1, 'Jack')
print("classMates 指定位置追加元素后：",classMates)

# 要删除list末尾的元素，用pop()方法
classMates.pop()
print("classMates 删除最后一个元素后：",classMates)

# 要删除指定位置的元素，用pop(i)方法
classMates.pop(1)
print("classMates 删除指定位置的元素后：",classMates)

# 要把某个元素替换成别的元素，可以直接赋值给对应的索引位置
classMates[1] = 'Sarah'
print("classMates 替换指定位置的元素后：",classMates)

# list里面的元素的数据类型也可以不同
L = ['Apple', 123, True]
print("list 不同类型元素展示:",L)

# list元素也可以是另一个list
s = ['python', 'java', ['asp', 'php'], 'scheme']
print("list 中含有 list 元素",s)

# 空 list 长度为 0
S = []
print("空 list 内容：",S)

L = [
    ['Apple', 'Google', 'Microsoft'],
    ['Java', 'Python', 'Ruby', 'PHP'],
    ['Adam', 'Bart', 'Bob']
]

# 打印Apple:
print(L[0][0])
# 打印Python:
print(L[1][1])
# 打印Bob:
print(L[2][2])
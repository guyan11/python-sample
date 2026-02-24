# 用花括号创建
a = {1,2,3}
# {1,2,3}
print(a)

# 用 set() 从其它可迭代对象创建
b = set({1,2,2,3,4})
print(b)

# 空集合只能用 set()，{} 是空字典
empty = set()
print(type(empty))  # <class 'set'>

s = {1,2,3}

# 添加元素
# 添加单个元素
s.add(4)
# 一次添加多个元素（可迭代对象）
s.update([5,6])
# {1, 2, 3, 4, 5, 6}
print(s)

# 删除存在的元素，不存在会报错 KeyError
s.remove(3)
# 删除元素，不存在也不会报错
s.discard(10)
# 随机弹出一个元素并返回
x = s.pop()
print("弹出的元素:", x)
print("现在的集合:", s)

# 判断元素是否在集合中
print(2 in s)

a = {1,2,3,4}
b = {3,4,5,6}

# 并集：a ∪ b
# {1, 2, 3, 4, 5, 6}
print(a | b)
print(a.union(b))

# 交集
print(a & b)
print(a.intersection(b))

# 差集 a - b (在 a 不在 b)
print(a - b)
print(a.difference(b))

# 对称差：在 a 或 b 中，但不同时在两边
print(a ^ b)
print(a.symmetric_difference(b))

nums = [1,2,2,3,3,3]
unique_nums = list(set(nums))
print(unique_nums)
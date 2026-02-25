# 基础用法
nums = [1,2,3,4,5]
squares = [x * x for x in nums]
print(squares)

# 加条件筛选
nums = [1,2,3,4,5,6]
even_squares = [x * x for x in nums if x % 2 == 0]
print(even_squares)

pairs = [(x,y) for x in range(3) for y in range(3)]
print(pairs)

s = "hello"
chars = [c.upper() for c in s]
print(chars)

d = {"a":1,"b":2,"c":3}
items = [f"{k} ={v}" for k,v in d.items()]
print(items)

L1 = ['Hello', 'World', 18, 'Apple', None]
L2 = [c.lower() for c in L1 if isinstance(c, str)]

# 测试:
print(L2)
if L2 == ['hello', 'world', 'apple']:
    print('测试通过!')
else:
    print('测试失败!')
classmates = ('Michael', 'Bob', 'Tracy')
print("classmates",classmates)
print("classmates的长度是:",len(classmates))

t = (1,2)
print("t 的内容：",t)

# 定义只有一个元素的 tuple
t = (1,)
print(" 只有一个元素的 tuple：",t)

# “可变的” tuple
t = ('a', 'b', ['A', 'B'])
t[2][0] = 'X'
t[2][1] = 'Y'
print(" 可变元素的 tuple :", t)
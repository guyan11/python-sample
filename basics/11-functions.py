# 基础函数定义与使用
def say_hello():
    print("Hello Python!")

# 函数定义
say_hello()

# 带参数和返回值
def add(a,b):
    return a+b

result = add(3,5)
print(result)

#默认参数
def greet(name,msg="你好"):
    print(f"{msg},{name}!")

greet("小明")
greet("小红","早上好")

# 可变参数
def sum_all(*numbers):
    total = 0
    for n in numbers:
        total += n
    return total

print(sum_all(1,2,3,4))
print(sum_all(10,20,30,5))

# 关键字可变参数
def show_info(**kwargs):
    for key,value in kwargs.items():
        print(key,"=>",value)

show_info(name="tom",age=18,city="Beijing")

# 带文档字符串的函数
def multiply(x:int,y:int) -> int:
    """返回 x 与 y 的乘积。"""
    return x * y

print(multiply(4,5))
print(multiply.__doc__)

# 匿名函数
square = lambda x: x * x
print(square(7))

# 递归函数
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)
print(factorial(5))

# 高阶函数，函数式编程
def apply(op,x,y):
    return op(x,y)

print(apply(add,3,4))
print(apply(lambda a,b:a*b,2,5))
from os import name
from re import L


def great(name):
    return f"Hello,{name}"

message = great("Alice")
print(message)

def add(a,b):
    return a+b

result = add(3,5)
print(f"加法结果：{result}")

def calculate(a,b,operation="add"):
    if operation == "add":
        return a+b
    elif operation == "subtract":
        return a-b
    elif operation == "multiply":
        return a*b
    elif operation == "divide":
        if b != 0:
            return a/b
        else:
            return "除数不能为 0"
print(f"默认参数：{calculate(3,5)}")
print(f"减法:{calculate(3,5,"subtract")}")
print(f"乘法:{calculate(3,5,"multiply")}")
print(f"除法:{calculate(3,5,"divide")}")

def multiple_returns(a,b):
    return a+b,a-b,a*b,a/b

sum_result,subtract_result,multiply_result,divide_result = multiple_returns(3,5)
print(f"和：{sum_result}")
print(f"差：{subtract_result}")
print(f"积：{multiply_result}")
print(f"除：{divide_result}")

def flexible_args(*args):
    print(f"可变参数:{args}")

flexible_args(1,2,3,4,5)

def keyword_args(**kwargs):
    print(f"关键字参数:{kwargs}")

keyword_args(name="Alice",age=30,city="New York")

def lambda_exaple():
    square = lambda x: x ** 2
    print(f"平方：{square(3)}")

    numbers = [1,2,3,4,5]
    squared_numbers = list(map(lambda x: x ** 2,numbers))
    print(f"平方列表：{squared_numbers}")

lambda_exaple()
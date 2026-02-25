# 基本迭代器用法：iter + next
nums = [10,20,30]

it = iter(nums)
print(next(it))
print(next(it))
print(next(it))

# 用迭代器模拟 for 循环内部逻辑
nums = [1,2,3]
it = iter(nums)

while True:
    try:
        x = next(it)
        print(x)
    except StopIteration:
        break

print("自定义迭代器类---------")
# 自定义迭代器类（实现 __iter__ 和 __next__）
class CountDown:
    def __init__(self,start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        val = self.current
        self.current -= 1
        return val

cd = CountDown(3)
for n in cd:
    print(n)
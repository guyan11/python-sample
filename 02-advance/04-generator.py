def count_up_to(n):
    print("start")
    i = 1
    while i <= n:
        yield i
        i += 1
    print("end")

g = count_up_to(3)
for x in g:
    print(x)

# 用 next()手动取值
g = count_up_to(2)
print(next(g))
print(next(g))

print("-------")
gen = (x * x for x in range(5))

for v in gen:
    print(v)

print("-------")
def naturals():
    n = 1
    while True:
        yield n
        n += 1

for x in naturals():
    if x > 5:
        break
    print(x)
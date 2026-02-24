person = {
    "name": "Alice",
    "age": 25,
    "city": "Beijing"
}

print("dict person :",person)
person2 = dict(name="Bob", age=30, city="Shanghai")
print("dict person2 : ",person2)
person2['address'] = 'changping'
print("dict person2 address: ",person2)
print("'Thomas' in d",'Thomas' in person2)

print(person["name"])      # 访问：Alice
print(person.get("age",30))   # 安全访问：25（不存在时不会报错，可给默认值）

person["age"] = 26         # 修改
person["job"] = "Engineer" # 新增键值对

# 删除指定 key
del person["city"]
# 删除并返回对应的值   
age = person.pop("age")
print("pop person ",person)
person.clear()
print("clear person ",person)


person = {"name": "Alice", "age": 25, "city": "Beijing"}

# 遍历 key
for key in person.keys():
    print(key)

# 遍历 value
for value in person.values():
    print(value)

# 同时遍历 key 和 value
for key,value in person.items():
    print(key,"==>",value)

person = {"name": "Alice", "age": 25}
if "age" in person:
    print(" 有 age 这个键")

# 使用 setdefault：如果不存在就设置默认值
person.setdefault("city", "Beijing")  # 不存在则添加
person.setdefault("age", 18)          # 已存在则不改变

# 合并更新（Python 3.9+）
extra = {"city": "Shanghai", "job": "Engineer"}
person |= extra        # 或者 person.update(extra) 兼容更早版本
print("合并后的 person:",person)
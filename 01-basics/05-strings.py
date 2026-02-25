text = "Hello Python World"

print(f"原始字符串：{text}")
print(f"大写：{text.upper()}")
print(f"小写：{text.lower()}")
print(f"首字母大写：{text.capitalize()}")
print(f"每个单词首字母大写:{text.title()}")

print(f"长度：{len(text)}")
print(f"查找'Python':{text.find("Python")}")
print(f"替换:{text.replace('Python','Java')}")
print(f"分割：{text.split(' ')}")

name = "Alice"
age = 25
formatted = f"姓名：{name},年龄：{age}"
print(f"f-string 格式化：{formatted}")

formatted2 = "姓名:{},年龄:{}".format(name,age)
print(f"format 格式化：{formatted2}")

formatted3 = "姓名: %s,年龄：%d" % (name,age)
print(f"% 格式化：{formatted3}")

text2 = "    Hello    "
print(f"去除空格：'{text2.strip()}'")

email = "user@example.com"
print(f"是否包含@：{'@' in email}")
print(f"是否以.com 结尾:{email.endswith('.com')}")
print(f"是否以 user 开头：{email.startswith('user')}")

text3 = "Python is awsome"
print(f"切片[0:6]:{text3[0:6]}")
print(f"切片[7:9]: {text3[7:9]}")
print(f"切片[::-1]:{text3[::-1]}")

multiline = """第一行
第二行
第三行"""
print(f"多行字符串：\n{multiline}")
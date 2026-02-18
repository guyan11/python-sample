number_int =42
number_float = 3.14
string_text = "Hello Python"
boolean_value = True
none_value = None
list_data = [1,2,3,4,5]
dict_data = {"name":"Alice","age":25}
tuple_data = (1,2,3,4,5)
set_data = {1,2,3,4}

print(f"整数:{number_int},类型：{type(number_int)}")
print(f"浮点数：{number_float},类型：{type(number_float)}")
print(f"字符串：{string_text},类型：{type(string_text)}")
print(f"布尔值：{boolean_value},类型:{type(boolean_value)}")
print(f"空值：{none_value},类型：{type(none_value)}")
print(f"列表：{list_data},类型：{type(list_data)}")
print(f"字典：{dict_data},类型：{type(dict_data)}")
print(f"元组：{tuple_data},类型:{type(tuple_data)}")
print(f"集合:{set_data},类型:{type(set_data)}")

typ_conversion = str(number_int)
print(f"类型转换：{typ_conversion},类型：{type(typ_conversion)}")
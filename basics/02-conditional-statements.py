age = 11

if age < 18:
    print("未成年人")
elif age == 18:
    print("刚成年")
else:
    print("成年人")

score = 79

if score >=90:
    grade = "A"
elif score >=80:
    grade = "B"
elif score >=70:
    grade = "C"
elif score >=60:
    grade = "D"
else:
    grade = "E"
print(f"成绩：{score},等级:{grade}")

is_student = True
has_discount = True
if is_student and has_discount:
    print("享受学生折扣")
elif is_student or has_discount:
    print("可以享受部分折扣")
else:
    print("不享受任何折扣")

nest_contidition = 25
if nest_contidition > 20:
    if nest_contidition < 30:
        print("年龄在20到30岁之间")
    else:
        print("年龄在30岁以上")
else:
    print("年龄在20岁以下")

ternary = "成年人" if age >= 18 else "未成年人"
print(f"三元运算符结构:{ternary}")
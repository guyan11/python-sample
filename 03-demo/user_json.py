import json
import csv
import os

class User:
    def __init__(self,name,age,email):
        self.name = name
        self.age = age
        self.email = email

    def to_dict(self):
        return {
            "name":self.name,
            "age":self.age,
            "email":self.email
        }

users = [
    User("Alice",28,"alice@example.com"),
    User("Bob",32,"bob@example.com"),
    User("Charlie",25,"charlie@example.com")
]

print("====================")
user_dicts = [user.to_dict() for user in users]
json_output = json.dumps(user_dicts,indent=2,ensure_ascii=False)
print(json_output)
print("====================")
user_dicts = [user.to_dict() for user in users if user.age < 30]
json_output = json.dumps(user_dicts,indent=2,ensure_ascii=False,sort_keys=True)
print(json_output)
print("====================")
user_dicts = sorted([user.to_dict() for user in users if user.age < 30],key=lambda x:x["age"])
json_output = json.dumps(user_dicts,indent=2,ensure_ascii=False,sort_keys=True)
print(json_output)

csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "user.csv")
with open(csv_path,"w",newline='',encoding='utf-8') as f:
    writer = csv.DictWriter(f,fieldnames=["name","age","email"])
    writer.writeheader()
    writer.writerows(user_dicts)
print(f"user.csv 已生成:{csv_path}")
import json

with open("student.json", "r", encoding="utf-8") as file:
    student = json.load(file)
print(student["name"])
print(student["age"])
print(student["city"])
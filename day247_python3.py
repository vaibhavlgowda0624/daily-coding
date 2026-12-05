import json

with open("students.json", "r") as file:
    students = json.load(file)

for student in students:
    result = "Pass" if student["marks"] >= 40 else "Fail"
    print(student["name"], "-", result)

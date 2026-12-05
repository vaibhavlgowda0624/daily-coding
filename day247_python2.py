import json

with open("students.json", "r") as file:
    students = json.load(file)

average = sum(s["marks"] for s in students) / len(students)

print("Average marks:", average)

import json

students = [
    {"name": "Rahul", "marks": 85},
    {"name": "Priya", "marks": 92},
    {"name": "Arjun", "marks": 78}
]

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

print("Student data exported")

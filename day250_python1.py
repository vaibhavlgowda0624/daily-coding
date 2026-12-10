students = [
    {"name": "Rahul", "marks": [80, 75, 90]},
    {"name": "Priya", "marks": [95, 88, 92]},
    {"name": "Arjun", "marks": [65, 70, 72]}
]

for student in students:
    average = sum(student["marks"]) / len(student["marks"])
    print(student["name"], "Average:", round(average, 2))

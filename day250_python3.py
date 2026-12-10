import csv

students = [
    ["Rahul", 81.67],
    ["Priya", 91.67],
    ["Arjun", 69.0]
]

with open("performance_report.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Student", "Average Marks"])
    writer.writerows(students)

print("Performance report exported")

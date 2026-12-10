students = {
    "Rahul": 81.67,
    "Priya": 91.67,
    "Arjun": 69.0
}

ranking = sorted(
    students.items(),
    key=lambda item: item[1],
    reverse=True
)

for position, (name, marks) in enumerate(ranking, start=1):
    print(position, name, marks)

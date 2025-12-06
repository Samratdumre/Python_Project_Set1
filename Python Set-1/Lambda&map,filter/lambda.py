students = [
    {"name": "Samrat", "marks": 70},
    {"name": "Samman", "marks": 85},
    {"name": "Hari", "marks": 60}
]

students_sorted = sorted(students, key=lambda x: x["marks"])
print(students_sorted)

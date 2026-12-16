students = [
    {"name": "Ram", "marks": 80},
    {"name": "Shyam", "marks": 45},
    {"name": "Mohan", "marks": 90}
]

toppers = [
    student["name"]
    for student in students
    if student["marks"] >= 80
]
print(toppers)
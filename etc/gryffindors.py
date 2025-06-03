students = [
    {"name": "Hermione", "house": "Gryffindor"},
    {"name": "Harry", "house": "Gryffindor"},
    {"name": "Ron", "house": "Gryffindor"},
    {"name": "Draco", "house": "Slytherin"},
]

gryff = [
    student["name"] for student in students if student["house"] == "Gryffindor"
]

for gryffs in sorted(gryff):
    print(gryffs)

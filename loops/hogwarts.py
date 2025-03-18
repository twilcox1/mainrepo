##students = ["Hermione", "Harry", "Ron"] - list
##for student in students:
##    print(student)
##for i in range(len(students)):
##    print(i + 1, students[i])
## keys - values

##students = {
##    "hermione": "Gryffindor",
##    "Harry": "Gryffindor",
##    "Ron": "Gryffindor",
##    "Draco": "Slyherin",
##}

## print(students["hermione"])
##for student in students:
##    print(student, students[student], sep=", ")

students = [
    {"name": "Hermione", "house": "Gryffindor", "patronus": "Otter"},
    {"name": "Harry", "house": "Gryffindor", "patronus": "stag"},
    {"name": "Ron", "house": "gryffindor", "patronus": "jack russell terrier"},
    {"name": "Draco", "house": "Slytherin", "patronus": None}
]

for student in students:
    print(student["name"], student["house"], student["patronus"], sep=", ")


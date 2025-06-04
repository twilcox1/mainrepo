students = [
    {"name": "Hermione", "house": "Gryffindor"},
    {"name": "Harry", "house": "Gryffindor"},
    {"name": "Ron", "house": "Gryffindor"},
    {"name": "Draco", "house": "Slytherin"},
]

def is_gryffindor(s):
    if s["house"] == "Gryffindor":
        return s["house"] == "Gryffindor"

gryffindors = filter(is_gryffindor, students)

##gryff = [
##    student["name"] for student in students if student["house"] == "Gryffindor"
##]

##for gryffs in sorted(gryff):
##    print(gryffs)

import csv


students = []
with open("students.csv") as file:
    reader = csv.DictReader(file)
    ##reader = csv.reader(file)
    for row in reader:
    ##for name, month in reader:
        students.append({"name": row['name'], "month": row['month']})






    ##for line in file:
    ##    name, month = line.rstrip().split(',')
    ##    student = {"name": name, "month": month}
    ##    students.append(student)


##def get_name(student):
##    return student["name"]


                                    ##same as calling the get_name function from above.
for student in sorted(students, key=lambda student: student['name']):
    print(f"{student['name']} was born in {student['month']}")





        ##student = {} alternative to line 5
        ##student["name"] = name
        ##student["month"] = month









        ##students.append(f"{name} was born in {month}")







##for student in sorted(students):
##    print(student.title())






    ##for line in file:
    ##    name, month = line.strip().split(',')
    ##    print(f"{name} was born in {month}")



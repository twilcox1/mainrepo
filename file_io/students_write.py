import csv

name = input("what's your name? ")
month = input("what month were you born in? ")

with open("students.csv", "a") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "month"])
    writer.writerow({"name": name, "month": month})



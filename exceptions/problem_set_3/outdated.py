[
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

date = (input("enter a date: ")).strip()
if "/" in date:
    date = date.split("/")
    for day, spot in date:
        date[day]


else:
    print("omg?")


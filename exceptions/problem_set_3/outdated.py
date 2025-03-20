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
    for day in date:
        a = date[day.zfill(2)]
        print(a)

else:
    print("omg?")


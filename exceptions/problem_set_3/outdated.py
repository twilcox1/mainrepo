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
    for d in date:
        print(d.zfill(2))
else:
    print("omg?")


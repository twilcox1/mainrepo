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
    date = [day.zfill(2) for day in date]
    print(f"{date[2]}-{date[1]}-{date[0]}")


else:
    print("omg?")


month = [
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

convert = {}
for index, num in enumerate(month):
    convert[fruit] = index + 1
    print(convert)

## convert = {num: index + 1 for index, num in enumerate(month)}
print(convert)

date = (input("enter a date: ")).strip().title()
if "/" in date:
    date = date.split("/")
    date = [day.zfill(2) for day in date]
    print(f"{date[2]}-{date[1]}-{date[0]}")
elif date in month:




else:
    print("omg?")


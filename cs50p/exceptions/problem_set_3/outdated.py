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
    convert[num] = index + 1
print(convert)

## convert = {num: index + 1 for index, num in enumerate(month)}


date = (input("enter a date: ")).title().strip()
if "/" in date:
    date = date.split("/")
    date = [day.zfill(2) for day in date]
    print(f"{date[2]}-{date[1]}-{date[0]}")
else:
    mon_nam = date.split()[0]
    if mon_nam in month and int(date.split()[1]) <= 31:
        print(f"{date.split()[2]}-{convert[mon_nam]}-{date.split()[1]}")










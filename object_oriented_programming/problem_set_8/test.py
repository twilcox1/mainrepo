from datetime import date, datetime, timedelta

today = date.today()
dob = date.fromisoformat("1993-10-18")
new = (today - dob) * 24 * 60
print(today)
print(dob)
print(new)

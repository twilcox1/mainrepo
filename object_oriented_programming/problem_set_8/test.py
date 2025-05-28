from datetime import date, datetime, timedelta

today = date.today()
dob = datetime(1993, 10, 10)
new = today - dob
print(new)

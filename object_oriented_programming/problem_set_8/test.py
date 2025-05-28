from datetime import date, datetime, timedelta

today = date.today()
dob = date.fromisoformat("1993-10-18")
new = (today - dob)
new = new.total_seconds()
print(new)

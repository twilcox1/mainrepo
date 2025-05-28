from datetime import date, datetime, timedelta
import inflect
p = inflect.engine()


today = date.today()
dob = date.fromisoformat("1993-10-18")
new = (today - dob)
new = new.total_seconds()
print(new)

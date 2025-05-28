from datetime import date, datetime, timedelta
import inflect
p = inflect.engine()


today = date.today()
dob = date.fromisoformat("1993-10-18")
new = (today - dob)
new = int(new.total_seconds())
print(new)
print(f"{p.number_to_words(new, andword="")} minutes")

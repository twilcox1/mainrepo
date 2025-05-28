from datetime import date, datetime, timedelta
import inflect
p = inflect.engine()


today = date.today()
dob = date.fromisoformat("1993-10-18")
new = int((today - dob).total_seconds())
new = new / 60
print(new)
print(f"{p.number_to_words(new, andword="")} minutes")

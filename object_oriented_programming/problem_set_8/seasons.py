from datetime import date, datetime, timedelta
import sys
import inflect

p = inflect.engine()

class Measurelife:
    today = date.today()
    def __init__(self, dob):
        self.dob = dob
        self.diff = Measurelife.calculate(dob)
    def __str__(self):
        return(f"{p.number_to_words(self.diff, andword="")} minutes")


    @classmethod
    def calculate(cls, dob):
        a = int((cls.today - dob).total_seconds())
        return a












def main():
    try:
        birth = date.fromisoformat(input("Date of Birth: "))
    except Exception:
        sys.exit("invalid format. YYYY-MM-DD")
    print(birth)
    Measurelife(dob=birth)
    print(Measurelife)

if __name__ == "__main__":
    main()

from datetime import date, datetime, timedelta
import sys
import inflect

class Measurelife:
    today = date.today()
    def __init__(self, dob):
        self.dob = dob
    def __str__(self):
        ...


    @classmethod
    def calculate(cls, dob):
        return int((cls.today - dob).total_seconds())












def main():
    try:
        birth = date.fromisoformat(input("Date of Birth: "))
    except Exception:
        sys.exit("invalid format. YYYY-MM-DD")

    Measurelife(dob=birth)
    MeasureLife.

if __name__ == "__main__":
    main()

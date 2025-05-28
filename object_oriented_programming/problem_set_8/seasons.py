from datetime import date, datetime, timedelta

class Measurelife:
    def __init__(self, dob):
        self.dob = dob
    def __str__(self):
        ...

    @classmethod
    def calculate(cls, dob):
        today = datetime.today










def main():
    birth = input("Date of Birth: ")
    Measurelife(dob=birth)

if __name__ == "__main__":
    main()

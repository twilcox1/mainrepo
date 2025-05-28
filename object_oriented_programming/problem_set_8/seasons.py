from datetime import date, datetime, timedelta

class Measurelife:
    today = date.today()
    def __init__(self, dob):
        self.dob = dob
    def __str__(self):
        return(f"{})


    @classmethod
    def calculate(cls, dob):
        return cls.today - dob










def main():
    birth = input("Date of Birth: ")
    Measurelife(dob=birth)

if __name__ == "__main__":
    main()

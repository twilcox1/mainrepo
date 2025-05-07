import re
import sys


def main():
    print(check_pattern(input("Hours: ")))

def check_pattern(a):
    pattern = r"^([1-9]|1[0-2])(:[0-5][0-9])? ?(am|pm) to ([1-9]|1[0-2])(:[0-5][0-9])? ?(am|pm)$"
    match = re.fullmatch(pattern, a)
    if match:
        print(convert(match))
    else:
        raise ValueError("Please enter correct format. HH:MM AM/PM to HH:MM AM/PM")



def convert(match):
    h1, m1, p1, h2, m2, p2 = match.groups()
    m1 = m1 if m1 else ":00"
    m2 = m2 if m2 else ":00"
    h1 = int(h1)
    h2 = int(h2)

    if p1.lower() == "am":
        h1 = 0 if h1 == 12 else h1
    elif p1.lower() == "pm":
        h1 = 12 if h1 == 12 else h1 + 12
    elif p2.lower() == "am":
        h2 = 0 if h2 == 12 else h2
    elif p2.lower() == "pm":
        h2 = 12 if h2 == 12 else h2 + 12
    return f"{h1:02}{m1} to {h2:02}{m2}"




    ...


...


if __name__ == "__main__":
    main()

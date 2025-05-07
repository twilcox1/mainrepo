import re
import sys


def main():
    print(check_pattern(input("Hours: ")))

def check_pattern(a):
    pattern = r"^([1-9]|1[0-2])(:[0-5][0-9])? ?(am|pm) to ([1-9]|1[0-2])(:[0-5][0-9])? ?(am|pm)$"
    match = re.fullmatch(pattern, a)
    if match:
        print("yes")
        print(convert(match))
    else:
        print("no")



def convert(match):
    h1, m1, p1, h2, m2, p2 = match.groups()
    m1 = m1 if m1 else ":00"
    m2 = m2 if m2 else ":00"
    h1 = int(h1)
    h2 = int(h2)

    if p1.lower() == "am":
        h1 = 0 if h1 == 12 else h1 = h1
        print(h1)





    ...


...


if __name__ == "__main__":
    main()

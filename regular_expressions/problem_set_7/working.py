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
    if p1 == "am" and int(h1) == 12:
        print(f"0{m1}")
    elif p1 == "am":
        return f"{int(h1):02}{m1}"
    elif p1 == "pm" and int(h1) == 12:
        print(f"{h1}{m1}")
    elif p1 == "pm":
        print(f"{int(h1) + 12}{m1}")
    if p2 == "am" and int(h2) == 12:
        return f"0{m1}"
    elif p2 == "am":
        return f"{int(h2):02}{m2}"
    elif p2 == "pm" and int(h2) == 12:
        return f"{int(h2):02}{m2}"
    elif p2 == "pm":
        return f"{int(h2):02}{m2}"
    



    ...


...


if __name__ == "__main__":
    main()

import re
import sys


def main():
    print(convert(input("Hours: ")))

def check_pattern(a):
    pattern = r"^([1-9]|1[0-2]):?([0-5]?[0-9]|[60])? ?(?:am|pm) to ([1-9]|1[0-2]):?([0-5]?[0-9]|[60])? ?(?:am|pm)"
    match = re.fullmatch(pattern, a)
    if match:
        first = convert(match.group(1))
        second = convert(match.group(2))



def convert(match):


    ...


...


if __name__ == "__main__":
    main()

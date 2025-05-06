import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    pattern = r"^([1-9]|1[0-2]):?([0-5]?[0-9]|[60])? ?(?:am|pm)?"
    match = re.fullmatch(pattern, s)
    if match:
        print("true")
    else:
        print("false")

    ...


...


if __name__ == "__main__":
    main()

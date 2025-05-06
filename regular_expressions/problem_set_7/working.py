import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    pattern = r"[0-2]?[0-9] ?[am|pm]?"
    match = re.search(pattern, s)
    if match:
        print("true")
    else:
        print("false")

    ...


...


if __name__ == "__main__":
    main()

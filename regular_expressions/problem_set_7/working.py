import re
import sys


def main():
    print(check_pattern(input("Hours: ")))

def check_pattern(a):
    pattern = r"^([1-9]|1[0-2]:?[0-5]?[0-9]|[60])? ?(?:am|pm) to ([1-9]|1[0-2]):?([0-5]?[0-9]|[60])? ?(?:am|pm)"
    match = re.fullmatch(pattern, a)
    if match:
        print("yes")
    else:
        print("no")



def convert(match):


    ...


...


if __name__ == "__main__":
    main()

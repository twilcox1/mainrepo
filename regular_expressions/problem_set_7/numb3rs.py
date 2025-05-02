import re
import sys


def main():
    address = input("IPv4 Address: ")
    validate(address)


def validate(ip):
    pattern = r"/(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)/"
    match = re.search(pattern, ip)
    if match:
        print("valid")
        print(match)
    else:
        print("invalid")


if __name__ == "__main__":
    main()

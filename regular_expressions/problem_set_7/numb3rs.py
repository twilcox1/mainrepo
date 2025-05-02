import re
import sys


def main():
    address = input("IPv4 Address: ")
    validate(address)

def validate(ip):
    pattern = r""
    match = re.search(pattern, ip)
    if match:
        print("valid")
        print(match)
    else:
        print("invalid")




if __name__ == "__main__":
    main()

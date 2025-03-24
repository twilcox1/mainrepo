import random

def main():
    a = get_level()
    generate_integer(a)

def get_level():
    while True:
        level = input("Level: ")
        try:
            level = int(level)
            return False
        except ValueError:
            print("enter a level 1-3")

def generate_integer(l):
    if l not in [1, 2, 3]:
        raise ValueError



if __name__ == "__main__":
    main()

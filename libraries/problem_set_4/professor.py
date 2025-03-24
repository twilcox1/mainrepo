import random

def main():
    a = get_level()
    while True:
        try:
            b = generate_integer(a)
            return b
        except ValueError:
            a =get_level()

def get_level():
    while True:
        level = input("Level: ")
        try:
            level = int(level)
            return level
        except ValueError:
            print("enter a level 1-3")

def generate_integer(l):
    if l in [1, 2, 3]:
        




if __name__ == "__main__":
    main()

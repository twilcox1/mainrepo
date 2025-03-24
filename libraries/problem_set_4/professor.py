import random

def main():
    get_level()

def get_level():
    while True:
        level = input("Level: ")
        try:
            level = int(level)
            return False
        except ValueError:
            print("enter a level 1-3")

##def generate_integer(l):



if __name__ == "__main__":
    main()

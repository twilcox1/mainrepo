import random

def main():
    get_level()

def get_level():
        while True:
            level = input("level: ")
            if level > 0:
                answer = random.randrange(0, level)
                return False
            elif level <= 0:
                print("enter a positive value")


main()

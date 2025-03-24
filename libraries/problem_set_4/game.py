import random

def main():
    get_level()

def get_level():
        while True:
            level = input("level: ")
            try:
                 level = int(level)
            except ValueError:
                 print("Enter a valid number")
            if level > 0:
                 answer = random.randrange(0, level)
                 return answer
            elif level <= 0:
                print("enter a positive value")


main()

import random

def main():
    get_level()

def get_level():
        while True:
            level = int(input("level: "))
            if level > 0:
                 answer = random.randrange(0, level)
                 return answer
            elif level <= 0:
                print("enter a positive value")


main()

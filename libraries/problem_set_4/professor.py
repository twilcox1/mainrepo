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
    if l not in [1, 2, 3]:
        raise ValueError
    elif l == 1:
        return random.randrange(0, 9)
    elif l == 2:
        return random.randrange(10, 99)
    elif l == 3:
        return random.randrange(100, 999)




if __name__ == "__main__":
    main()

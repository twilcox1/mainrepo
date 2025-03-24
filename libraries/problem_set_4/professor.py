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
    count = 0
    if l in [1, 2, 3]:
        while count <= 10:
            count += 1
            if l == 1:
                x = random.randrange(0, 9)
                y = random.randrange(0, 9)
                z = x + y
                g = input(f"{x} + {y} = ")
                try:
                    g = int(g)
                    return g
                except ValueError:
                    continue
            if g == z:
                print("great job")





    else:
        raise ValueError





if __name__ == "__main__":
    main()

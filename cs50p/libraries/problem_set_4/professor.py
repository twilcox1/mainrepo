import random
def main():
    points = 0
    count = 0
    a = get_level()
    while count < 10:
        try:
            x = generate_integer(a)
            y = generate_integer(a)
            count += 1
        except ValueError:
            a = get_level()
        else:
            answer = x + y
            if check_work(x, y) == answer:
                points += 1
            else:
                continue
    print(f"points:{points}")

def check_work(x, y):
    answer = x + y
    time = 0
    while time < 3:
        try:
            guess = int(input(f"{x} + {y} = "))

        except ValueError:
            print("EEE")
            time += 1
        else:
            if guess == answer:
                return answer
            elif guess != answer:
                time += 1
                print("EEE")
    if time >= 3:
        print(f"{x} + {y} = {answer}")

def get_level():
    while True:
        level = input("Level: ")
        try:
            level = int(level)
            return level
        except ValueError:
            print("enter a level 1-3")

def generate_integer(l):
    if int(l) not in [1, 2, 3]:
        raise ValueError
    elif l == 1:
        return random.randrange(0, 9)
    elif l == 2:
        return random.randrange(10, 99)
    elif l == 3:
        return random.randrange(100, 999)




if __name__ == "__main__":
    main()

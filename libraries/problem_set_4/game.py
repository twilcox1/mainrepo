import random

def main():
    while True:
        level = input("level: ")
        if level > 0:
            answer = random.randrange(0, level)
            return False
        elif level <= 0:
            print("enter a positive value")
    while True:
        guess = input("Guess: ")
        if guess == answer:


main()

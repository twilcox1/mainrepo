import random

def main():
    level = input("level: ")
    answer = random.randrange(0, level)
    while True:
        guess = input("Guess: ")
        if guess == answer:
            

main()

import random

cards = ["jack", "queen", "king"]

def main():
    print(random.sample(cards, k=2)) ##without replacement
 ##   print(random.choices(cards, k=2)) ##with replacement aka can get multiple of the same choice

main()

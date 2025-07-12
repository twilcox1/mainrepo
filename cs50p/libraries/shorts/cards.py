import random

cards = ["jack", "queen", "king"]

def main():
   random.seed(0) ##for debugging. random choice that always repeats
##    print(random.sample(cards, k=2)) ##without replacement
   print(random.choices(cards, weights=[50, 40, 10], k=2)) ##with replacement aka can get multiple of the same choice

main()

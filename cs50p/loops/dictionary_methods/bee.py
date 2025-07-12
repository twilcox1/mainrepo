word = {"PAIR": 4, "HAIR": 4, "CHAIR": 5, "GRAPHIC": 7}

def main():
    print("Welcome to Spelling Bee!")
    for words, points in word.items():
        print(f"{words} was worth {points}")

##    print("Your letters are: A I P C R H G")
##    while len(word) > 0:
##        print(f"{len(word)} words left!")
##        guess = input("Guess a word: ")
##        if guess == "GRAPHIC":
##            word.clear()
##            print("You've won the game!!!")
##        if guess in word.keys():
##            points = word.pop(guess)
##            print(F"Good job! You've scored {points} points.")

        #todo: check if guess is in dict

##    print("That's the game!")


main()

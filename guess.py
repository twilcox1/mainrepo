def get_guess():
    guess = input("Enter a guess: ")
    return guess

def main():
    guess = get_guess()
    if int(guess) == 50:
        print("Correct!")
    else:
        print("WRONG")


main()

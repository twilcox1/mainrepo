import random

def main():
    answer = get_answer()
    guess_game(answer)

def get_answer():
        while True:
            level = input("level: ")
            try:
                 level = int(level)
            except ValueError:
                 print("Enter a valid number")
                 continue
            if level > 0:
                answer = random.randrange(0, level)
                return answer
            elif level <= 0:
                print("enter a positive value")
def guess_game(a):
     while True:
          guess = input("Guess")
          try:
               guess = int(guess)
          except ValueError:
               print("Enter a positive number")
            if guess < 0:
                print("enter a positive number!")
            elif guess == a:
            print("Just right!")
            elif guess > a:
                print("Too large!")
            elif guess < a:
               print("Too small!")



main()

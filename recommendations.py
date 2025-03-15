def main():
    difficulty = input("Difficult or casual?")
    if not (difficulty == "Difficult" or difficulty == "Casual"):
        print("Enter a valid number of players")

    playercount = input("Multiplayer or Singleplayer")

    if difficulty == "Difficult":
        if playercount == "Multiplayer":
            recommend("Poker")
        elif playercount == "Singleplayer":
            recommend("Klondike")
        else:
            print("Enter a valid number of players")
    elif difficulty == "Casual":
        if playercount == "Multiplayer":
            recommend("Hearts")
        elif playercount == "Singleplayer":
            recommend("Clock")
        else:
            print("Enter a valid number of players")








def recommend(game):
    print("you might like", game)

main()

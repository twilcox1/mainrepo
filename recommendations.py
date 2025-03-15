def main():
    difficulty = input("Difficult or casual?")
    playercount = input("Multiplayer or Singleplayer")

    if difficulty == "Difficult":
        if playercount == "Multiplayer":
            recommend("Poker")
        elif playercount == "SinglePlayer":
            recommend("Klondike")
        else:
            recommend("Enter a valid number of players")
    elif difficulty == "Casual":
        if playercount == "Singleplayer":
            
    else:
        if playercount == "Multiplayer":
            recommend("Hearts")
        else:
            recommend("Clock")







def recommend(game):
    print("you might like", game)

main()

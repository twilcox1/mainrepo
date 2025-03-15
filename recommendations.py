def main():
    difficulty = input("Difficult or casual?")
    if difficulty == "Difficult" or difficulty == "Casual":
        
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
    else:
        print("enter a valid difficulty")








def recommend(game):
    print("you might like", game)

main()

def main():
    difficulty = input("Difficult or casual?")
    playercount = input("Multiplayer or Singleplayer")

    if difficulty == "Difficult":
        if playercount == "Multiplayer":
            recommend("Poker")
        else:
            recommend("Klondike")
    else:
        if playercount == "Multiplayer":
            recommend("Hearts")
        else:
            recommend("Clock")







def recommend(game):
    print("you might like", game)

main()

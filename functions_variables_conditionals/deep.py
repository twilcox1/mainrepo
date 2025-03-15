answer = input("What is the the answer to the great question of life, the universe and everything? ").strip().casefold().replace("-", " ")
if answer == "42" or answer == "forty two":
    print("yes")
else:
    print("No")


groceries = {

}

while True:
    try:
        fruit = input("Fruit: ").upper()
        if fruit not in groceries.keys():
          groceries.update({fruit: 1})
        elif fruit in groceries.keys():
            groceries[fruit] += 1



        print(groceries)
    except EOFError:
        print("")
        break

for key, value in sorted(groceries.keys()):
    print(f"{value} {key}")






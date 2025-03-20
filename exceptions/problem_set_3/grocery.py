groceries = {

}

while True:
    fruit = input("Fruit: ").upper()
    try:
        if fruit not in groceries.keys():
          groceries.update({fruit: 1})
        elif fruit in groceries.keys():
            groceries[fruit] += 1



        print(groceries)
    except EOFError:
        return False


for key, value in groceries:
    print(f"{value} {key}")




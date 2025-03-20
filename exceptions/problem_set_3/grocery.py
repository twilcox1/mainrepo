groceries = {

}

while True:
    fruit = input("Fruit: ")
    try:
        if fruit not in groceries.keys():
          groceries.update({fruit: 1})
        elif fruit in groceries.keys():
            groceries.update[fruit: 2]
            print(groceries)



        print(groceries)
    except Exception:
        pass




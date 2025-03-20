groceries = {

}

while True:
    fruit = input("Fruit: ")
    try:
        groceries.update({fruit: + 1})

        print(groceries)
    except Exception:
        pass




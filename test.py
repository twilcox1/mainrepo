while True:
    a = int(input("height: "))
    b = 0
    if a == 0:
        break
    while a > b:
        b += 1
        c = a - b
        print((" " * c) + ("#" * b ))




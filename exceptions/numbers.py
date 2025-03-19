def main():
    x = get_int()
    print(F"x is {x}")

def get_int():
    while True:
        try:
            return int(input("What is x? "))
            ##x = int(input("What is x? "))
        except ValueError:
            pass
            ##print("x is not an integer")

main()



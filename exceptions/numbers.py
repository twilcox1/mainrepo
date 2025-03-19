def main():
    x = get_int("what's x? ")
    print(F"x is {x}")

def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
            ##x = int(input("What is x? "))
        except ValueError:
            pass
            ##print("x is not an integer")

main()



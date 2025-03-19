def main():
    fraction = get_fraction("What is the fraction? ")
    print(f"{fraction}")

def get_fraction(x):
    while True:
        try:
            return eval(input(x *2))
        except NameError:
            pass
main()



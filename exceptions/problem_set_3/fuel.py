def main():
    fraction = get_fraction("What is the fraction? ")
    print(f"{int(fraction * 100)}%")

def get_fraction(x):
    while True:
        try:
            return eval(input(x))
        except NameError:
            pass
main()



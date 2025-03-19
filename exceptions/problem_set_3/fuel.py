def main():
    fraction = get_fraction("What is the fraction? ")
    print(f"{int(fraction * 100)}%")

def get_fraction(x):
    while True:
        try:
            answer = input(x)
            if eval(answer) > 1:
                pass
        except NameError:
            pass
        except ZeroDivisionError:
            pass
main()



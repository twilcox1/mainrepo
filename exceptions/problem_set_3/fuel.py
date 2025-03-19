def main():
    fraction = get_fraction("What is the fraction? ")
    print(f"{int(fraction * 100)}%")

def get_fraction(x):
    while True:
        try:
            answer = eval(input(x))
            if answer > 1:
                raise NameError
            if answer < 0:
                raise NameError
            else:
                return answer
        except NameError:
            pass
        except ZeroDivisionError:
            pass
main()



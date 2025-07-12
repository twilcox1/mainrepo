def main():
    fraction = get_fraction("What is the fraction? ")
    fraction = fraction * 100
    if fraction >= 99:
        print("F")
    elif fraction <= 1:
        print("E")
    else:
        print(f"{int(fraction)}%")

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
        except Exception:
            pass
main()



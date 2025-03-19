def main():
    fraction = get_fraction("What is the fraction? ")
    print(f"{int(fraction * 100)}%")

def get_fraction(x):
    while True:
        try:
            answer = eval(input(x))
            if eval(answer) > 1:
                pass
            if eval(answer) < 0:
                pass
            else:
                return answer
        except NameError:
            pass
        except ZeroDivisionError:
            pass
main()



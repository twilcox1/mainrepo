def main():
    fract = input("enter a fraction x/y: ")
    percent = convert(fract)
    gauge(percent)

    ...


def convert(fraction):
    fraction = fraction.split('/')
    x = int(fraction[0])
    y = int(fraction[1])
    if y == 0:
        
    return round(x / y * 100)




    ...


def gauge(percentage):
    ...


if __name__ == "__main__":
    main()

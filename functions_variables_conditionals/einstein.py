def calculate(text):
    speed_of_light = 300000000
    num = int(text)
    energy = num * speed_of_light ** 2
    return energy

def main():
    mass = input("What is the mass in kilograms? ")
    print(calculate(mass))

main()


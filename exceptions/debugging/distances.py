distances = {
    "voyager 1": "163",
    "Voyager 2": "136",
    "Pioneer 10": "80 AU",
    "New Horizons": "58",
    "Pioneer 11": "44 AU"
}

def main():
    spacecraft = input("enter a spacecraft: ")
    m = convert(distances[spacecraft])
    print(f"{m} m away")

def convert(a):
    return a * 149597870700

main()


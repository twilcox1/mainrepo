distances = {
    "Voyager 1": 163,
    "Voyager 2": 136,
    "Pioneer 10": 80,
    "New Horizons": 58,
    "Pioneer 11": 44
}

def main():
    for distance in distances.values():
        print(f"{distance} AU is {convert(distance)} m")
##    for i in distances.keys():
##        print(f"{i} is {distances[i]} AU from earth")


def convert(au):
    return au * 149597870700
main()

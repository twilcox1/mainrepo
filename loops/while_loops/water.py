from soil import sample

def main():
    moisture = sample()
    print(f"moisture is {moisture}%")

    while moisture > 20:
        moisture = sample()
        print(f"moisture is {moisture}%")

    print("time to water")

main()

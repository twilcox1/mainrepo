def main():
    greet = input(" ").lower().strip()
    print(value(greet))

def value(greeting):
    if "hello" in str(greeting):
        return 0
    elif greeting.startswith('h'):
        return 20
    else:
        return 100


if __name__ == "__main__":
    main()

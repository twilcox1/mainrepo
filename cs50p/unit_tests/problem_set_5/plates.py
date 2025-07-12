def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    s = str(s)
    if len(s) > 6 or len(s) < 2:
        return False
    if not s[:2].isalpha():
        return False
    num_found = False
    for index, char in enumerate(s):
        if char.isdigit():
            if char == "0" and not num_found:
                return False
            num_found = True
        elif num_found:
            return False
    if not s.isalnum():
        return False
    return True

if __name__ == "__main__":
    main()

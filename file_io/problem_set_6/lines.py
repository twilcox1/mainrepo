import sys


def main():
    check_sys()
    valid = 0
    exist = sys.argv[1]
    with open(exist, "r", encoding="utf8") as f:
        content = f.readlines()
        for row in content:
            if len(row.strip()) > 0:
                if not row.strip().startswith("#") and not row.strip().startswith("##"):
                    valid += 1
    print(valid)


def check_sys():
    if len(sys.argv) < 2:
        sys.exit("too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    elif sys.argv[1].endswith(".py") == False:
        sys.exit("Not a python file")

    try:
        with open(sys.argv[1], "r"):
            return
    except FileNotFoundError:
        sys.exit("File does not exist")


if __name__ == "__main__":
    main()

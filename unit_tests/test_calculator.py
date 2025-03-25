from calculator import square

def main():
    test_square()

def test_square():
    for r in range(-10, 10):
        try:
            assert square(r) == r * r
        except AssertionError:
            print(f"{r} is not equual to r squared")
    ##assert square(2) == 4
    ##assert square(3) == 9


if __name__ == "__main__":
    main()

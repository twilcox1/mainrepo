def main():
    short = input("what would you like to shorten? ")
    what = shorten(short)
    print(what)



def shorten(word):
    twt = ""
    for i in word:
        if i not in "aeiou":
            twt += i
    return twt
    ...


if __name__ == "__main__":
    main()

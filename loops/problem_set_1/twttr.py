def main():
    twt = input("input: ").casefold()
    print(remove_vowel(twt))

def remove_vowel(i):
    for letter in i:
        if i in "a e i o u":
            letter.replace("")
            return letter



main()

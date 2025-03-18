def main():
    twt = input("input: ").casefold()
    print(remove_vowel(twt))

def remove_vowel(i):
    for letter in i:
        if letter in "aeiou":
            i.replace("")
            return letter



main()

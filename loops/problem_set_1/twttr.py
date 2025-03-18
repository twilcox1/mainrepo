def main():
    twt = input("input: ").casefold()
    print(remove_vowel(twt))

def remove_vowel(i):
    return i in "aeiou"

main()

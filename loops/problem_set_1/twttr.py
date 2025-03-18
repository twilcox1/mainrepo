def main():
    twt = input("input: ").casefold()
    print(remove_vowel(twt))

def remove_vowel(i):
    apple = ""
    for letter in i:
        if letter not in "aeiou":
            apple + letter
        return apple





main()

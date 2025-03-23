import emoji

def main():
    e = input("input: ")
    print(emojiz(e))

def emojiz(em):
    try:
        emoji.emojize(em)
    except Exception:
        print("not a valid input")

main()


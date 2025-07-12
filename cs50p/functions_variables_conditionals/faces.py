def convert(text):
    text = text.replace(":)","🙂")
    text = text.replace(":(", "🙁")
    return text

def main():
    a = input("enter a message: ")
    print(convert(a))

main()







##print("How're you?")
##a = input()

##convertface = a.replace(":(", "🙁").replace(":)", "🙂")

##print(convertface)


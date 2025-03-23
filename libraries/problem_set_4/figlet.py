import sys
from pyfiglet import Figlet

def main():
    text = input("Input: ")
    print(fig(text))

def fig(txt):
    if len(sys.argv) == 2:
        try:
            f = Figlet(font=sys.argv[2])
            return f.renderText(txt)
        except Exception:
            print("incorrect arguments entered")

main()




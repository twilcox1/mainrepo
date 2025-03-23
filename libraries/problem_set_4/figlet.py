import sys
from pyfiglet import Figlet

def main():
    text = input("Input: ")
    print(fig(text))

def fig(txt):
    if len(sys.argv) == 3 and sys.argv[1] == "-f" or sys.argv[1] == "--font":
        try:
            f = Figlet(font=sys.argv[2])
            return f.renderText(txt)
        except Exception:
            print("incorrect arguments entered")
    elif len(sys.argv) != 3 or len(sys.argv) != 0:
        sys.exit("wrong arguments")



main()




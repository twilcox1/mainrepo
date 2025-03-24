import sys
from pyfiglet import Figlet

def main():
    text = input("Input: ")
    print(fig(text))

figlet = Figlet()
font_list = figlet.getFonts()
if len(sys.argv) != 1 and len(sys.argv) != 3:
    sys.exit("enter correct arguments")
elif len(sys.argv) == 3 and sys.argv[1] != "-f" and sys.argv[1] != "--font":
    sys.exit("first argument -f or --font")
elif len(sys.argv) == 3 and sys.argv[2] not in font_list:
     sys.exit("enter a valid font name")

def fig(txt):
        try:
            f = Figlet(font=sys.argv[2])
            return f.renderText(txt)
        except Exception:
            print("incorrect arguments entered")




main()




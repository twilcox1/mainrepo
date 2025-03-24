import sys
from pyfiglet import Figlet
import random

def main():
    text = input("Input: ")
    print(fig(text))

figlet = Figlet()
font_list = figlet.getFonts()
if len(sys.argv) != 1 and len(sys.argv) != 3:
    sys.exit("enter correct number arguments")
elif len(sys.argv) == 3 and sys.argv[1] != "-f" and sys.argv[1] != "--font":
    sys.exit("first argument -f or --font")
elif len(sys.argv) == 3 and sys.argv[2] not in font_list:
     sys.exit("enter a valid font name")

def fig(txt):
    if len(sys.argv) == 3:
        figlet.setFont(font=sys.argv[2])
        return figlet.renderText(txt)
    elif len(sys.argv) == 1:
        figlet.setFont(font=random.choice(font_list))
        return figlet.renderText(txt)




main()




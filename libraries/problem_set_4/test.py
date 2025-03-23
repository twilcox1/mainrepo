from pyfiglet import Figlet
import sys
figlet = Figlet()
font_list = figlet.getFonts()

if len(sys.argv) > 1 and sys.argv[1] not in font_list:
    sys.exit("invalid font name")
else:
    print(sys.argv[1])

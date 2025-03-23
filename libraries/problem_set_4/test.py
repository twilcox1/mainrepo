from pyfiglet import Figlet
import sys

f = Figlet(font=sys.argv[2])
print(f.renderText('apple'))

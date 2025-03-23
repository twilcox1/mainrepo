import sys
import pyfiglet

def main():
    text = input("Input: ")
    print(fig(text))

def fig(txt):
    if len(sys.argv) == 2:
        

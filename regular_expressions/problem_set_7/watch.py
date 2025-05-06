import re
import sys

def main():
    print(parse(input("HTML: ")))

def parse(s):
    pattern = r".*?src=[\"\'](?:https?:)?//(?:www\.)?youtube\.com/embed/([^\"\']+)"
    match = re.search(pattern, s)
    if match:
        print('true')
    else:
        print('invalid')

main()

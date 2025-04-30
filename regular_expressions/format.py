import re

name = input("whats your name? ").strip()
matches = re.search(r"(^.+, .+$)", name)
print(matches)

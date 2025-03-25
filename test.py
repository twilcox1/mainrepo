import re
city = input("what is your city & state? ")
delimiter = r"[\s+]"
print(re.split(delimiter, city))
r"\s+"

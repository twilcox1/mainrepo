import re
city = input("what is your city & state? ")
delimiter = r"[,]"
print(re.split(delimiter, city))
r"\s+"

import re
city = input("what is your city & state? ")
delimiter = r"[, ]"
apple = re.split(delimiter, city)
print(apple)
print(f"{apple[0]}_{apple[1]}{apple[3]}")
##r"\s+"

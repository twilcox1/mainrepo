import re
city = input("what is your city & state? ")
delimiter = r"[ ]"
apple = re.split(delimiter, city)
print(f"{apple[0]}_{apple[1]}{apple[2]}")
##r"\s+"

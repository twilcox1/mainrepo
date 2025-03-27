
names = []

with open("names.txt") as file:
    ##for line in sorted(file):
        ##print(f"hello, {line.strip()}")
        ##names.append(line.rstrip())
    for line in file:
        names.append(line.strip())

for name in sorted(names):
    print(f"hello, {name}")


##for name in sorted(names):
##    print(f"hello, {name}")

##for _ in range(3):
##    name = input("what's your name? ")
##    with open("names.txt", "a") as file:
##        file.write(f"{name}\n")

##with open("names.txt", "r") as filez:
##    lines = filez.readlines()
##for line in lines: print(f"hello, {line.strip()}")  use this for sorting

    ##for line in filez: print(f"hello, {line.strip()}")






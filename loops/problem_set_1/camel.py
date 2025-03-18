def main():
    string = input("enter camelCase: ")
    print(snake_case(string))
new = ""
def snake_case(i):
    for char in i:
        if char.islower():
            new + char
        elif char.isupper():
            new + "_" + char.casefold()
        return new






main()




# while True:
#     a = int(input("height: "))
#     b = 0
#     if a == 0:
#         break
#     while a > b:
#         b += 1
#         c = a - b
#         d = (" " * c) + ("#" * b )
#         e = "".join(reversed(d))
#         print(d + ' ' + e)

a = int(input("change due: "))
quarters = 0
dimes = 0
nickles = 0
pennies = 0
while True:
    if a >= 25:
        a -= 25
        quarters += 1
        continue
    elif a >= 10:
        a -= 10
        dimes += 1
        continue
    elif a >= 5:
        a-= 5
        nickles += 1
        continue
    elif a >= 1:
        a -= 1
        pennies += 1
        if a >
    print(f"quarters:{quarters} dimes:{dimes} nickles:{nickles} pennies:{pennies}")
    break








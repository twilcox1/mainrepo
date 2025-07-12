answer = input("Greeting: ").strip().casefold()
if answer.startswith("hello"):
    print("$0")
elif answer.startswith("h") == True:
    print("$20")
else:
    print("100")



import sys
##try:
##    print("hello, my name is", sys.argv[1])
##except IndexError:
##    print("too few arguments")

if len(sys.argv) == 2:
    print("hello my name is", sys.argv[1])
else:
    print("what is your name?")


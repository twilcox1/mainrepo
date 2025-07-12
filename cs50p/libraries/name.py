import sys
##try:
##    print("hello, my name is", sys.argv[1])
##except IndexError:
##    print("too few arguments")

if len(sys.argv) < 2:
    sys.exit("Too few arguments")
##   print("too few arguments")
##elif len(sys.argv) > 2:
##    print("too many arguments")
##    sys.exit("too many arguments")

for arg in sys.argv[1:]: #-1 counts from the opposite direction
    print("hello, my name is", arg)


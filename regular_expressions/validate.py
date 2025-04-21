import re

email = input("what's your email? ").strip()

if re.search(".+@.+.edu", email):
    print("valid")
else:
    print("invalid")




##if re.search(".+@.+", email):
##    print("valid")
##else:
##    print("invalid")



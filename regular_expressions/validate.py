import re

email = input("what's your email? ").strip()

##if re.search(r"^[^@]+@[^@]+\.edu$", email):
##if re.search(r"^[a-zA-z0-9_]+@[a-zA-z0-9_]+\.edu$", email)
if re.search(r"^\w+@(\w+\.)?\w+\.edu$", email, re.IGNORECASE):
    print("valid")
else:
    print("invalid")




##if re.search(".+@.+", email):
##    print("valid")
##else:
##    print("invalid")



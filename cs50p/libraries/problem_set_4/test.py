import inflect
p = inflect.engine()
list = ["tommy"]

print(f"adieu, adieu, to {p.join((list))}")

name = input("whats your name? ").strip()
if "," in name:
    last, first = name.split(', ')

print(f"hello, {first} {last}")

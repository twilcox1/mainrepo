class Jar:
    cookie = "🍪"
    def __init__(self, capacity=12):
        self.capacity = Jar.capacity
        ...
    def __str__(self):
        return f"{cookie * size}"
    def deposit(self, n):
        self.n = n
        return 1

    def withdraw(self, n):
        ...

    @property
    def capacity(self):
        ...


    @property
    def size(self):
        ...

def main ():
    j = Jar()
    j.deposit(n=2)
    print(j)
main()





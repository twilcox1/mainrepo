class Jar:
    cookie = "🍪"
    def __init__(self, capacity=12):
        self.capacity = capacity
    def __str__(self):
        return f"{cookie * size}"
    def deposit(self, n):
        self.n = n
        return Jar.size + self.n

    def withdraw(self, n):
        ...

    @property
    def capacity(self):
        ...

    @property
    def size(self):
        ...

def main ():
    Jar.deposit(n=2)
    print(Jar)
main()





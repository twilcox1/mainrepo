class Jar:
    cookie = "🍪"
    def __init__(self, capacity=12):
        self.capacity = capacity
        ...
    def __str__(self):
        return f"{cookie * size}"
    def deposit(self, n):
        self.n = n
        return Jar.size + self.n

    def withdraw(self, n):
        ...

    @property
    def capacity(self):
        capacity = 12
        capacity = self.capacity
        return capacity

    @property
    def size(self):
        ...

def main ():
    j = Jar()
    j.deposit(n=2)
    print(j)
main()





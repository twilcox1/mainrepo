class Jar:
    cookie = "🍪"
    def __init__(self, capacity=12):
        self.capacity = capacity
        ...
    def __str__(self):
        cookie = "🍪"
        return f"{cookie * self.size}"
    def deposit(self, n):
        self.n = n
        return 1

    def withdraw(self, n):
        ...

    @property
    def capacity(self):
        ...
    @capacity.setter
    def capacity(self, c):
        c = self.capacity


    @property
    def size(self):
        self.size = self

    @size.setter
    def size(self, s=0):
        self.s = s

def main ():
    j = Jar()
    j.deposit(n=2)
    j.size(s=3)
    print(j)

main()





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
        return self.capacity
    @capacity.setter
    def capacity(self, c=12):
        self.capacity = c


    @property
    def size(self):
        return self.size

    @size.setter
    def size(self, s=0):
        self.size = s

def main ():
    j = Jar()
    j.deposit(n=2)
    j.size(s=3)
    print(j)

main()





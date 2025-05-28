class Jar:
    cookie = "🍪"
    def __init__(self, capacity=12):
        self.capacity = capacity
        self._size = None
        ...
    def __str__(self):
        cookie = "🍪"
        return f"{cookie * self.size}"
    def deposit(self, n):
        self.n = n
        self._size + n if self._size + n < self.capacity else raise ValueError("too many cookies for the jar")

    def withdraw(self, n):
        ...

    @property
    def capacity(self):
        return self._capacity
    @capacity.setter
    def capacity(self, c):
        self._capacity = c


    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, s=0):
        self._size = s


def main ():
    j = Jar()
    j.size = 10
    j.deposit(n=2)
    print(j)

main()





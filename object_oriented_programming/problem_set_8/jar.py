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
        if self._size + n <= self.capacity:
            self._size += n
        else:
            raise ValueError("too many cookies in the cookie jar")

    def withdraw(self, n):
        self.n = n
        if self._size - n >= 0:
            self._size -= n
        else:
            raise ValueError("too few cookies to complete withdraw")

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
    j.size = 4
    print(j)
    j.deposit(n=6)
    print(j)
    j.withdraw(n=2)
    print(j)
    print(j.capacity)
    print(j.size)

main()





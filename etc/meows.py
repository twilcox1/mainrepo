##class Cat:
##    MEOWS = 3

##    def meow(self):
##        for _ in range(Cat.MEOWS):
##            print("meow")

##cat = Cat()
##cat.meow()

def meow(n: int):
    """
    meow n times
    :param n: Number of times to meow
    :type n: int
    :raise TypeError: if n is not an int
    :return: a string of n meows 1 per line
    :rtype: str
    """
    for _ in range(n):
        print("meow")

number: int = input("Number: ")
meow(number)

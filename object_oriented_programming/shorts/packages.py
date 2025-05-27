class Package:
    def __init__(self, number, sender, receiver, weight):
        self.number = number
        self.sender = sender
        self.receiver = receiver
        self.weight = weight


def main():
    packages = [
        Package(number=1, sender="Alice", receiver="Bob", weight=10),
        Package(number=2, sender="Bob", receiver="Charlie", weight=5)
    ]
    for package in packages:
        print(f"Package: {package.number}\nSender: {package.sender}\nReceiver: {package.receiver}\nWeight: {package.weight}")



main()

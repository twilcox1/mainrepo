class Package:
    cost_per_kg = 
    def __init__(self, number, sender, receiver, weight):
        self.number = number
        self.sender = sender
        self.receiver = receiver
        self.weight = weight

    def __str__(self):
        return f"Package: {self.number}\nSender: {self.sender}\nReceiver: {self.receiver}\nWeight: {self.weight}kg"
    def calculate_cost(self, cost_per_kg):
        ...


def main():
    packages = [
        Package(number=1, sender="Alice", receiver="Bob", weight=10),
        Package(number=2, sender="Bob", receiver="Charlie", weight=5)
    ]
    for package in packages:
        print(package)



main()

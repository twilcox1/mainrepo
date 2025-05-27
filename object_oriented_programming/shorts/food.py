class Food:
    def __init__(self, ingredients, hearts):
        self.ingredients = ingredients
        self.hearts = Food.calculate_hearts(ingredients)
    @classmethod
    def calculate_hearts(ingredients):


def main():
    mushroom_skewer = Food(ingredients=["Mushroom", "Hearty Mushroom"])

main()


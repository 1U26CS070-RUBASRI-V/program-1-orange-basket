class Orange:

    def __init__(self, color, weight):
        self.color = color
        self.weight = weight

    def display(self):
        print("Orange Color:", self.color)
        print("Orange Weight:", self.weight, "grams")


class Basket:

    def __init__(self):
        self.oranges = []

    def add_orange(self, orange):
        self.oranges.append(orange)
        print(orange.color, "orange added to basket.")

    def display_basket(self):
        print("\nBasket Contents:")
        for orange in self.oranges:
            orange.display()

    def total_weight(self):
        total = 0
        for orange in self.oranges:
            total += orange.weight
        print("Total Weight:", total, "grams")


orange1 = Orange("Red", 150)
orange2 = Orange("Green", 120)
orange3 = Orange("Orange", 180)

basket = Basket()

basket.add_orange(orange1)
basket.add_orange(orange2)
basket.add_orange(orange3)

basket.display_basket()

basket.total_weight()

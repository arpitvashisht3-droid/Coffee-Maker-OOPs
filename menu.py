class MenuItem:
    def __init__(self, name, water, milk, coffee, cost):
        self.name = name
        self.cost = cost
        self.ingredients = {
            "water": water,
            "milk": milk,
            "coffee": coffee
        }
class Menu:
    def __init__(self):
        self.menu = [
            MenuItem(name="latte", water=200, milk=150, coffee=24, cost=250),
            MenuItem(name="espresso", water=50, milk=0, coffee=18, cost=210),
            MenuItem(name="cappuccino", water=250, milk=50, coffee=24, cost=300),
            MenuItem(name="frappuccino",water=180,milk=200, coffee=30, cost=260),
            MenuItem(name="hazelnut", water=200, milk=180, coffee=24, cost=240),
        ]

    def get_items(self):
        menu = "\n☕ Welcome to Café ☕\n\n"
        for item in self.menu:
            menu += f"{item.name.title():<18} ₹{item.cost}\n"
        return menu

    def find_drink(self, order_name):
        for item in self.menu:
            if item.name == order_name:
                return item
        print("Sorry that item is not available.")
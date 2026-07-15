class MoneyMachine:
    CURRENCY = "₹"
    NOTE_VALUES = {
        "₹10 notes": 10,
        "₹20 notes": 20,
        "₹50 notes": 50,
        "₹100 notes": 100
    }
    def __init__(self):
        self.profit = 0
        self.money_received = 0

    def report(self):
        print(f"Money: {self.CURRENCY}{self.profit}")

    def process_notes(self):
        print("Please insert notes.")
        for note in self.NOTE_VALUES:
            self.money_received += int(input(f"How many {note}?: ")) * self.NOTE_VALUES[note]
        return self.money_received

    def make_payment(self, cost):
        self.process_notes()
        if self.money_received >= cost:
            change = round(self.money_received - cost, 2)
            print(f"Here is {self.CURRENCY}{change} in change.")
            self.profit += cost
            self.money_received = 0
            return True
        else:
            print("Sorry that's not enough money. Money refunded.")
            self.money_received = 0
            return False
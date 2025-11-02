from abc import ABC, abstractmethod

# Encapsulation: Item class hides internal data
class Item:
    def __init__(self, name, price, quantity):
        self.__name = name
        self.__price = price
        self.__quantity = quantity

    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity

    def reduce_quantity(self, amount):
        if amount <= self.__quantity:
            self.__quantity -= amount
            return True
        return False

    def restock(self, amount):
        self.__quantity += amount

    def __str__(self):
        return f"{self.__name} - ${self.__price} - Stock: {self.__quantity}"

# Abstraction: Abstract User class
class User(ABC):
    def __init__(self, username):
        self.username = username

    @abstractmethod
    def view_inventory(self, inventory):
        pass

# Inheritance + Polymorphism
class Admin(User):
    def view_inventory(self, inventory):
        print(f"\n[Admin View] Inventory for {self.username}:")
        for item in inventory.items:
            print(item)

    def add_item(self, inventory, name, price, quantity):
        inventory.add_item(Item(name, price, quantity))
        print(f"{name} added to inventory.")

    def remove_item(self, inventory, name):
        if inventory.remove_item(name):
            print(f"{name} removed from inventory.")
        else:
            print(f"{name} not found in inventory.")

class Customer(User):
    def view_inventory(self, inventory):
        print(f"\n[Customer View] Inventory for {self.username}:")
        for item in inventory.items:
            print(f"{item.get_name()} - ${item.get_price()} - Available: {item.get_quantity()}")

    def purchase_item(self, inventory, name, quantity):
        item = inventory.get_item(name)
        if item and item.get_quantity() >= quantity:
            item.reduce_quantity(quantity)
            print(f"{self.username} purchased {quantity} x {name}")
        else:
            print(f"Sorry, {name} is out of stock or insufficient quantity.")

# Inventory class
class Inventory:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def remove_item(self, name):
        for item in self.items:
            if item.get_name() == name:
                self.items.remove(item)
                return True
        return False

    def get_item(self, name):
        for item in self.items:
            if item.get_name() == name:
                return item
        return None

# Demo
def main():
    inventory = Inventory()

    admin = Admin("AdminUser")
    customer = Customer("Alice")

    # Admin adds items
    admin.add_item(inventory, "Laptop", 1200, 5)
    admin.add_item(inventory, "Mouse", 25, 20)

    # Both users view inventory
    admin.view_inventory(inventory)
    customer.view_inventory(inventory)

    # Customer purchases item
    customer.purchase_item(inventory, "Laptop", 1)
    customer.purchase_item(inventory, "Mouse", 2)

    # Admin removes item
    admin.remove_item(inventory, "Mouse")

    # Final inventory view
    admin.view_inventory(inventory)

if __name__ == "__main__":
    main()
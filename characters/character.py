from characters.inventory import Inventory

class Character:
    def __init__(self, name, items):
        self.__name = name
        self.__inventory = Inventory(items)

    def __repr__(self):
        return f"{self.__name}\n{self.__inventory}"
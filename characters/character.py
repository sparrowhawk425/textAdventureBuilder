from characters.inventory import Inventory

class Character:
    def __init__(self, name, items=[]):
        self.__name = name
        self.__inventory = Inventory(self, items)

    def __repr__(self):
        return f"{self.__name}\n{self.__inventory}"
    
    def GetName(self):
        return self.__name
    
    def GetInventory(self):
        return self.__inventory
    
    def AddItem(self, item):
        self.__inventory.AddItem(item)
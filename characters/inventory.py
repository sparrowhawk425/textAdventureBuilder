from items.item import Item

class Inventory:
    def __init__(self, items):
        self.__items = items

    def __repr__(self):
        return f"Inventory:\n{self.__items}"

    def AddItem(self, item):
        self.__items.append(item)

    def RemoveItem(self, item):
        if self.HaveItem(item):
            self.__items.remove(item)
        return item

    def GetItems(self):
        return self.__items
    
    def HaveItem(self, item):
        return item in self.__items
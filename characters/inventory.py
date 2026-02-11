from items.item import Item

class Inventory:
    def __init__(self, owner, items):
        self.__owner = owner
        self.__items = items
        for item in self.__items:
            item.SetOwner(self.__owner)

    def __repr__(self):
        return f"\tInventory:\n\t{', '.join(list(map(lambda i: i.GetName(), self.__items)))}"

    def GetOwner(self):
        return self.__owner
    
    def SetOwner(self, owner):
        self.__owner = owner

    def AddItem(self, item):
        item.SetOwner(self)
        self.__items.append(item)

    def RemoveItem(self, item):
        if self.HaveItem(item):
            self.__items.remove(item)
        return item

    def GetItems(self):
        return self.__items
    
    def HaveItem(self, item):
        return item in self.__items
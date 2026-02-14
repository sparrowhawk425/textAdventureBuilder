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
        item.SetOwner(self.__owner)
        self.__items.append(item)

    def RemoveItem(self, item):
        if self.HaveItem(item):
            self.__items.remove(item)
            item.SetOwner(None)
            return item
        return None
    
    def GetItem(self, name):
        for item in self.__items:
            if item.GetName().lower() == name:
                return item
        return None

    def GetItems(self):
        return self.__items
    
    def HaveItem(self, item):
        return item in self.__items
    
    def Clear(self):
        self.__items = []
from items.item import Item

class Inventory:
    def __init__(self, owner, items: list[Item]) -> None:
        self.__owner = owner
        self.__items = items
        for item in self.__items:
            item.SetOwner(self.__owner)

    def __repr__(self) -> str:
        return f"\tInventory:\n\t{', '.join(list(map(lambda i: i.GetName(), self.__items)))}"

    def GetOwner(self):
        return self.__owner
    
    def SetOwner(self, owner) -> None:
        self.__owner = owner

    def AddItem(self, item: Item) -> None:
        item.SetOwner(self.__owner)
        self.__items.append(item)

    def RemoveItem(self, item: Item) -> Item:
        if self.HaveItem(item):
            self.__items.remove(item)
            item.SetOwner(None)
            return item
        return None
    
    def GetItem(self, name: str) -> Item:
        for item in self.__items:
            if item.GetName().lower() == name:
                return item
        return None

    def GetItems(self) -> list[Item]:
        return self.__items
    
    def HaveItem(self, item: Item) -> bool:
        return item in self.__items
    
    def Clear(self) -> None:
        self.__items = []
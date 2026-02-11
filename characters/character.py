import random
from characters.inventory import Inventory

class Character:
    def __init__(self, name, description, items=[], talk_lines=[]):
        self.__name = name
        self.__description = description
        self.__inventory = Inventory(self, items)
        self.__talk_lines = talk_lines

    def __repr__(self):
        return f"{self.__name}: {self.__description}\n{self.__inventory}"
    
    def GetName(self):
        return self.__name
    
    def GetInventory(self):
        return self.__inventory
    
    def AddItem(self, item):
        self.__inventory.AddItem(item)

    def Talk(self):
        size = len(self.__talk_lines)
        if size == 0:
            print("They don't want to talk to you")
        else:
            idx = random.randrange(size)
            print(f"{self.__name}: {self.__talk_lines[idx]}")


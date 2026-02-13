import random
from characters.inventory import Inventory

class Character:
    def __init__(self, name, description, items=[], talk_lines=[]):
        self.__name = name
        self.__description = description
        self.__inventory = Inventory(self, items)
        self.__talk_lines = talk_lines
        self.__goals = []

    def __repr__(self):
        return f"{self.__name}: {self.__description}\n{self.__inventory}"
    
    def GetName(self):
        return self.__name
    
    def SetName(self, name):
        self.__name = name

    def GetDescription(self):
        return self.__description
    
    def GetInventory(self):
        return self.__inventory
    
    def HasItem(self, item):
        return self.__inventory.HaveItem(item)
    
    def HasItemByName(self, name):
        return name in map(lambda i: i.GetName().lower(), self.__inventory.GetItems())
    
    def AddItem(self, item):
        self.__inventory.AddItem(item)

    def GetItem(self, name):
        return self.__inventory.GetItem(name)

    def RemoveItem(self, item):
        self.__inventory.RemoveItem(item)

    def Talk(self):
        size = len(self.__talk_lines)
        if size == 0:
            print("They don't have much to say")
        else:
            idx = random.randrange(size)
            print(f"{self.__name}: {self.__talk_lines[idx]}")

    def GetGoals(self):
        return self.__goals
    
    def AddGoal(self, goal):
        self.__goals.append(goal)

    def CheckGoals(self):
        for goal in self.__goals:
            goal.Check()

def give_item(from_char, to_char, item):
    print(f"{from_char.GetName()} gives {item.GetName()} to {to_char.GetName()}")
    from_char.RemoveItem(item)
    item.SetCanTake(True)
    to_char.AddItem(item)


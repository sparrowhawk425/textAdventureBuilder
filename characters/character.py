import random
from characters.inventory import Inventory

class Character:
    def __init__(self, name, description, items=[], talk_lines=[]):
        self.__name = name
        self.__description = description
        self.__inventory = Inventory(self, items)
        self.__talk_lines = talk_lines
        self.__goals = []
        self.__wont_take = []
        self.__secret_word = ""
        self.__secret_action = None

    def __repr__(self):
        return f"{self.__name}: {self.__description}\n{self.__inventory}"
    
    def GetName(self):
        return self.__name
    
    def SetName(self, name):
        self.__name = name

    def GetDescription(self):
        return self.__description
    def SetDescription(self, desc):
        self.__description = desc
    
    def GetInventory(self):
        return self.__inventory
    
    def HasItem(self, item):
        return self.__inventory.HaveItem(item)
    
    def HasItemByName(self, name):
        return name in map(lambda i: i.GetName().lower(), self.__inventory.GetItems())
    
    def AddItem(self, item):
        if item not in self.__wont_take:
            self.__inventory.AddItem(item)

    def GetItem(self, name):
        return self.__inventory.GetItem(name)

    def RemoveItem(self, item):
        self.__inventory.RemoveItem(item)

    def SetTalkLines(self, talk_lines):
        self.__talk_lines = talk_lines
        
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

    def RemoveGoal(self, goal):
        if goal in self.__goals:
            self.__goals.remove(goal)

    def CheckGoals(self):
        for goal in self.__goals:
            goal.Check()

    def AddWontTake(self, item):
        self.__wont_take.append(item)

    def RemoveWontTake(self, item):
        self.__wont_take.remove(item)

    def WontTake(self, item):
        return item in self.__wont_take
    
    def GetSecretWord(self):
        return self.__secret_word
    
    def SetSecretWord(self, word):
        self.__secret_word = word.lower()
    
    def HasSecretWord(self):
        return self.__secret_word != ""
    
    def GetSecretAction(self):
        return self.__secret_action
    
    def SetSecretAction(self, f_action, args):
        def wrapper():
            f_action(*args)
        self.__secret_action = wrapper

    def PerformSecretAction(self):
        if self.__secret_action is not None:
            self.__secret_action()
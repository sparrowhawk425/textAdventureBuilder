class Item:
    def __init__(self, name, description, owner=None, can_take=True):
        self.__name = name
        self.__description = description
        self.__owner = owner
        self.__can_take = can_take
    
    def __repr__(self):
        return f"{self.__name}: {self.__description}"
    
    def GetName(self):
        return self.__name
    
    def GetDescription(self):
        return self.__description
    
    def GetOwner(self):
        return self.__owner
    
    def SetOwner(self, owner):
        self.__owner = owner
    
    def CanTake(self):
        return self.__can_take
    
    def SetCanTake(self, can_take):
        self.__can_take = can_take
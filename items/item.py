class Item:
    def __init__(self, name, description, owner=None, can_pickup=True):
        self.__name = name
        self.__description = description
        self.__owner = owner
        self.__can_pickup = can_pickup
    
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
    
    def CanPickup(self):
        return self.__can_pickup
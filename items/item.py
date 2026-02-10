class Item:
    def __init__(self, name, owner=None, can_pickup=True):
        self.__name = name
        self.__owner = owner
        self.__can_pickup = can_pickup
    
    def __repr__(self):
        return f"{self.__name}"
    
    def GetName(self):
        return self.__name
    
    def GetOwner(self):
        return self.__owner
    
    def SetOwner(self, owner):
        self.__owner = owner
    
    def CanPickUp(self):
        return self.__can_pickup
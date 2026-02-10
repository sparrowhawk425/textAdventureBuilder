class Item:
    def __init__(self, name, can_pickup=True):
        self.__name = name
        self.__can_pickup = can_pickup
    
    def __repr__(self):
        return f"{self.__name}"
    
    def GetName(self):
        return self.__name
    
    def CanPickUp(self):
        return self.__can_pickup
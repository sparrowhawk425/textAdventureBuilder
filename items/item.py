

def cant_pick_it_up(lines):
    if len(lines) == 0:
        lines = [
                "You can't pick that up",
                "No really, you can't pick that up",
                "Are you dense? You can't pick that up",
                "Read my lips. You. Can't. Pick. That. Up.",
                "I give up. :( You've broken my spirit with your stupid attempts to pick that up",
                ":( Maybe if I ignore you, you'll go away",
                "**sigh**"
        ]
    idx = 0
    def wrapper():
        nonlocal lines
        nonlocal idx
        line = lines[idx]
        idx = (idx + 1) % len(lines)
        return line
    return wrapper

class Item:
    def __init__(self, name, description, owner=None, can_take=True, cant_pick_it_up_lines=[]):
        self.__name = name
        self.__description = description
        self.__owner = owner
        self.__can_take = can_take
        self.__cant_pick_it_up_lines = cant_pick_it_up_lines
        self.__cant_pick_it_up = cant_pick_it_up(self.__cant_pick_it_up_lines)

    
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

    def CantPickItUp(self):
        return self.__cant_pick_it_up()
    
class Container(Item):
    def __init__(self, name, description, owner=None, can_take=True, cant_pick_it_up_lines=[]):
        self.__items = []
        super().__init__(name, description, owner, can_take, cant_pick_it_up_lines)

    def AddItem(self, item):
        self.__items.append(item)

    def GetItem(self, name):
        for item in self.__items:
            if item.GetName().lower() == name.lower():
                return item
        return None
    
    def HasItem(self, item):
        return item in self.__items

    def GetDescription(self):
        str = super().GetDescription()
        if len(self.__items) > 0:
            str += f" Has: {', '.join(map(lambda i: i.GetDescription(), self.__items))}"
        return str
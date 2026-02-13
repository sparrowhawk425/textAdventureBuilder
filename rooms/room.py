
class Door:
    def __init__(self, room1, room2, is_one_way=False, is_locked=False, key=None, unlock_str="You unlocked the door", locked_str=""):
        self.__room1 = room1
        self.__room2 = room2
        self.__is_one_way = is_one_way
        self.__is_locked = is_locked
        self.__key = key
        self.__unlock_str = unlock_str
        self.__locked_str = locked_str
        if self.__locked_str == "" and self.__key is not None:
            self.__locked_str = f"You need the {self.__key.GetName()} to get there"

    def __repr__(self):
        str = f"Door connects {self.__room1.GetName()} and {self.__room2.GetName()}"
        if self.__is_locked:
            str += " and is locked"
            if self.__key is not None:
                str += f" and is unlocked by {self.__key.GetName()}"
        return str
    
    def GetConnectingRooms(self):
        return (self.__room1, self.__room2)
    
    def IsLocked(self):
        return self.__is_locked
    
    def IsOneWay(self):
        return self.__is_one_way

    def UnlockDoor(self, character):
        if not self.__is_locked:
            print("The door is not locked")
            return True
        if self.__key is None:
            print("I'm not sure how to open this door")
            return False
        if character.HasItem(self.__key):
            self.__is_locked = False
            print(self.__unlock_str)
            return True
        
        print(self.__locked_str)
        return False
 
def cant_pick_it_up():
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

class Room:
    def __init__(self, name, description, character=None, items=[], neighbors=[]):
        self.__name = name
        self.__description = description
        self.__character = character
        self.__items = items
        self.__neighbors = []
        self.__doors = {}
        self.__cant_pick_it_up = cant_pick_it_up()
        self.AddNeighbors(neighbors)

    def __repr__(self):
        str = f"{self.__description}\n"
        if self.__character is not None:
            str += f"{self.__character}\n"
        str += f"Items:\n{', '.join(list(map(lambda i: i.GetName(), self.__items)))}\nConnects to:\n"
        str += f"{', '.join(list(map(lambda r: r.GetName(), self.__neighbors)))}\n"
        return str

    def GetName(self):
        return self.__name
    
    def GetDescription(self):
        return self.__description
    
    def GetItems(self):
        return self.__items

    def HasItem(self, item):
        return item in self.__items
    
    def GetItem(self, name):
        for item in self.__items:
            if item.GetName().lower() == name.lower():
                return item
        return None
    
    def RemoveItem(self, item):
        if item in self.__items:
            if item.CanPickup():
                self.__items.remove(item)
                return item
            return self.__cant_pick_it_up()
        return f"I don't see {item} here"

    def HasCharacter(self, name):
        return self.__character is not None and self.__character.GetName().lower() == name
    
    def GetCharacter(self):
        return self.__character
    
    def GetNeighbors(self):
        return self.__neighbors
    
    def GetNeighbor(self, name):
        for room in self.__neighbors:
            if name.lower() == room.GetName().lower():
                return room
        return f"I don't see {name} here"
    
    # If adding a new room, add it to list of neighbors
    def AddNeighbor(self, room, door):
        if room not in self.__neighbors:
            self.__doors[room] = door
            self.__neighbors.append(room)
            # If the connection is two-way, add this to the other room
            if not door.IsOneWay():
                room.AddNeighbor(self, door)
    
    def AddNeighbors(self, rooms):
        for neighbor in rooms:
            self.AddNeighbor(neighbor, Door(self, neighbor))

    def GetDoor(self, room):
        if room in self.__doors:
            return self.__doors[room]
        return f"I don't see a way to reach {room.GetName()}"
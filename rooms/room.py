from functools import reduce

class Door:
    def __init__(self, room1, room2, is_one_way=False, is_locked=False, key=None, unlock_str="You unlocked the door", locked_str=""):
        self.__room1 = room1
        self.__room2 = room2
        self.__is_one_way = is_one_way
        self.__is_locked = is_locked
        self.__keys = []
        self.__unlock_str = unlock_str
        self.__locked_str = locked_str

        if key is not None:
            self.__keys.append(key)
            if self.__locked_str == "":
                self.__locked_str = f"You need the {key.GetName()} to get there"
        else:
            if self.__locked_str == "":
                self.__locked_str = "I'm not sure how get through here"

    def __repr__(self):
        str = f"Door connects {self.__room1.GetName()} and {self.__room2.GetName()}"
        if self.__is_locked:
            str += " and is locked"
            if len(self.__keys) > 0:
                str += f" and is unlocked by {self.__keys[0].GetName()}"
        return str
    
    def GetConnectingRooms(self):
        return (self.__room1, self.__room2)
    
    def IsLocked(self):
        return self.__is_locked
    
    def SetIsLocked(self, is_locked):
        self.__is_locked = is_locked
    
    def IsOneWay(self):
        return self.__is_one_way

    def AddKey(self, key):
        self.__keys.append(key)
    
    def SetUnlockStr(self, unlock_str):
        self.__unlock_str = unlock_str

    def SetLockedStr(self, locked_str):
        self.__locked_str = locked_str

    def UnlockDoor(self, character):
        if not self.__is_locked:
            print("The door is not locked")
            return True
        if len(self.__keys) > 0:
            if reduce(lambda k1, k2: k1 or k2, map(lambda k: character.HasItem(k), self.__keys)):
                self.__is_locked = False
                print(self.__unlock_str)
                return True
        
        print(self.__locked_str)
        return False

class Room:
    def __init__(self, name, description, character=None, items=[], neighbors=[]):
        self.__name = name
        self.__description = description
        self.__character = character
        self.__items = items
        self.__neighbors = []
        self.__doors = {}
        self.__goals = []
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
    
    def SetDescription(self, desc):
        self.__description = desc
    
    def GetItems(self):
        return self.__items

    def HasItem(self, item):
        return item in self.__items
    
    def GetItem(self, name):
        for item in self.__items:
            if item.GetName().lower() == name.lower():
                return item
        return None
    
    def AddItem(self, item):
        if item not in self.__items:
            self.__items.append(item)

    def RemoveItem(self, item):
        if item in self.__items:
            self.__items.remove(item)
            return item
        return f"I don't see {item} here"

    def HasCharacter(self, character):
        return self.__character == character
    
    def HasCharacterByName(self, name):
        return self.__character is not None and self.__character.GetName().lower() == name

    def GetCharacter(self):
        return self.__character

    def AddCharacter(self, character):
        self.__character = character

    def RemoveCharacter(self, character):
        if self.__character == character:
            self.__character = None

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
    
    def AddGoal(self, goal):
        self.__goals.append(goal)
    
    def RemoveGoal(self, goal):
        self.__goals.remove(goal)

    def CheckGoals(self):
        for goal in self.__goals:
            goal.Check()
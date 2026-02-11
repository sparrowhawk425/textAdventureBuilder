from characters.character import Character

class Room:
    def __init__(self, name, description, character=None, items=[], neighbors=[]):
        self.__name = name
        self.__description = description
        self.__character = character
        self.__items = items
        self.__neighbors = []
        self.AddNeighbors(neighbors)

    def __repr__(self):
        str = f"{self.__name}\n{self.__description}\n"
        if self.__character is not None:
            str += f"{self.__character}\n"
        str += f"Items:\n{self.__items}\nDoors:\n"
        for i in range(len(self.__neighbors)):
            room = self.__neighbors[i]
            str += f"{room.GetName()}"
            if i < len(self.__neighbors) - 1:
                str += ", "
        return str + "\n"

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
            return "You can't pick that up"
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
    def AddNeighbor(self, room, is_two_way=True):
        if room not in self.__neighbors:
            self.__neighbors.append(room)
            # If the connection is two-way, add this back to the other
            if is_two_way:
                room.AddNeighbor(self)
    
    def AddNeighbors(self, rooms):
        for neighbor in rooms:
            self.AddNeighbor(neighbor)
        
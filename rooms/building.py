
class MoveError(ValueError):
    def __init__(self, *args):
        super().__init__(*args)

class Building:
    def __init__(self, name, description, starting_room, characters=[]):
        self.__name = name
        self.__description = description
        self.__starting_room = starting_room
        self.__current_room = starting_room
        self.__characters = characters

    def __repr__(self):
        return f"{self.__name}: {self.__description}\nStart in {self.__starting_room.GetName()}"
    
    def GetName(self):
        return self.__name

    def GetDescription(self):
        return self.__description
    
    def GetStartingRoom(self):
        return self.__starting_room
    
    def GetCurrentRoom(self):
        return self.__current_room
    
    def GetAdjoiningRooms(self):
        return self.__current_room.GetNeighbors()
    
    def MoveToRoom(self, room):
        if room in self.__current_room.GetNeighbors():
            self.__current_room = room
        else:
            raise MoveError(f"You can't move to {room.GetName()}")
        
    def CheckCharacterGoals(self):
        for char in self.__characters:
            char.CheckGoal()

class MoveError(ValueError):
    def __init__(self, *args):
        super().__init__(*args)

class House:
    def __init__(self, name, starting_room, rooms):
        self.__name = name
        self.__starting_room = starting_room
        self.__current_room = starting_room
        self.__rooms = rooms

    def __repr__(self):
        return f"Start in {self.__starting_room.GetName()} of {self.__name}\nRooms:\n{self.__rooms}"
    
    def GetName(self):
        return self.__name

    def GetStartingRoom(self):
        return self.__starting_room
    
    def GetRooms(self):
        return self.__rooms
    
    def GetRoom(self, roomName):
        for room in self.__rooms:
            if roomName.lower() == room.GetName().lower():
                return room
        raise MoveError(f"Couldn't find room {roomName}")
    
    def GetCurrentRoom(self):
        return self.__current_room
    
    def GetAdjoiningRooms(self):
        return self.__current_room.GetNeighbors()
    
    def MoveToRoom(self, room):
        if room in self.__current_room.GetNeighbors():
            self.__current_room = room
        else:
            raise MoveError(f"You can't move to {room.GetName()}")
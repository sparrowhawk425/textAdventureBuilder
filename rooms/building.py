from rooms.room import Door

# TODO: incorporate level-specific command list?
class Building:
    def __init__(self, name, description, starting_room, player, commands=[]):
        self.__name = name
        self.__description = description
        self.__starting_room = starting_room
        self.__current_room = starting_room
        self.__player = player
        self.__commands = commands
        self.__player_goals = []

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
    
    def GetCommands(self):
        return self.__commands
    
    def AddPlayerGoal(self, goal):
        self.__player_goals.append(goal)

    def SetPlayerGoals(self, player):
        for goal in self.__player_goals:
            player.AddGoal(goal)
    
    def Clear(self):
        self.__current_room = self.__starting_room

    def MoveToRoom(self, room):
        if room in self.__current_room.GetNeighbors():
            door = self.__current_room.GetDoor(room)
            if isinstance(door, Door):
                if not door.IsLocked() or door.UnlockDoor(self.__player):
                    self.__current_room = room
            else:
                print(door) # Couldn't find a door to the requested room
        else:
            print(f"You can't move to {room.GetName()}")
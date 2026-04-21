from characters.player import Player
from commands.command import parse_command
from rooms.building import Building

from levels.manor import build_manor
from levels.zoo import build_zoo

class Exit:
    def __init__(self):
        self.__name = "Quit"
        self.__desc = "Exit the game"
    
    def GetName(self):
        return self.__name
    
    def GetDescription(self):
        return self.__desc
    
exit_game = Exit()

def level_select(player: Player) -> Building:
    levels = [build_manor(player), build_zoo(player), exit_game]
    print(f"Welcome {player.GetName()}. Where would you like to go?")
    level_desc = ""
    for l in levels:
        level_desc += f"'{l.GetName()}': {l.GetDescription()}\n"
    level = None
    while level is None:
        print(level_desc)
        level_name = input("Enter location: > ")
        level_name = level_name.strip().lower()
        for lev in levels:
            if lev.GetName().lower() == level_name:
                level = lev
                break
        if level is None:
            print("I didn't understand your selection. Tell me the name of the place you wish to visit")
    if level == exit_game:
        print("Thanks for playing")
        exit(0)

    print(f"You have entered the {level.GetName()}")
    return level

# TODO: Can we reset the level if you step out and then return? Since the objects are currently in the global scope,
#       they don't reset if you are able to return to the level select and reenter them. I can reset the starting room,
#       but items, characters and rooms will all retain any modifications
def game_loop(player: Player, level: Building) -> None:
    while True:
        if player.HasLost():
            print("You lose!")
            exit(0) # break
        if player.HasWon():
            print("You win!")
            keep_playing = ""
            while keep_playing != "yes" and keep_playing != "y" and keep_playing != "no" and keep_playing != "n":
                keep_playing = input("Do you want to keep playing?[y/n] > ")
                keep_playing = keep_playing.strip().lower()
            if keep_playing == "no" or keep_playing == "n":
                exit(0) # break
            player.SetHasWon(False)
            print("Remember, you can 'quit' at any time")
        current_room = level.GetCurrentRoom()
        print(f"You are currently in the {current_room.GetName()}")
        print(current_room.GetDescription())
        if current_room.GetCharacter() is not None:
            print(f"You can see {current_room.GetCharacter().GetName()} here")
        if len(current_room.GetItems()) > 0:
            if len(current_room.GetItems()) == 1:
                print(f"There is {', '.join(list(map(lambda i: i.GetName(), current_room.GetItems())))} here")
            else:
                print(f"There are {', '.join(list(map(lambda i: i.GetName(), current_room.GetItems())))} here")

        print(f"You can reach the {", ".join(list(map(lambda r: r.GetName(), current_room.GetNeighbors())))}")
        command_string = input("\nWhat would you like to do? > ")
        command = parse_command(command_string, level, player)
        if not command.Do():
            break
        player.CheckGoals()
        current_room.CheckGoals()
        print("\n")
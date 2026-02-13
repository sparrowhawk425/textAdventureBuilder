from characters.player import player
from levels.manor import manor_house
from commands.command import parse_command

def main():
    print("You can 'quit' at any time")
    name = input("What is your name? > ")
    player.SetName(name)
    print(f"Welcome {name}. Where would you like to go?")
    
    # Select level to play
    levels = [manor_house]
    level_desc = ""
    for l in levels:
        level_desc += f"'{l.GetName()}': {l.GetDescription()}\n"
    level = None
    while level is None:
        print(level_desc)
        level_name = input("Enter location: > ")
        for l in levels:
            if l.GetName().lower() == level_name.lower():
                level = l
        if level is None:
            print("I didn't understand your selection. Tell me the name of the place you wish to visit")

    print(f"You have entered the {level.GetName()}")
    while True:
        current_room = level.GetCurrentRoom()
        print(f"You are currently in the {current_room.GetName()}")
        print(current_room.GetDescription())
        if current_room.GetCharacter() is not None:
            print(f"You can see {current_room.GetCharacter().GetName()} standing here")
        if len(current_room.GetItems()) > 0:
            if len(current_room.GetItems()) == 1:
                print(f"There is {', '.join(list(map(lambda i: i.GetName(), current_room.GetItems())))} in the room")
            else:
                print(f"There are {', '.join(list(map(lambda i: i.GetName(), current_room.GetItems())))} in the room")

        print(f"You can reach the {", ".join(list(map(lambda r: r.GetName(), current_room.GetNeighbors())))}")
        command_string = input("What would you like to do? > ")
        command = parse_command(command_string, level, player)
        command.Do()
        print("\n")


if __name__ == "__main__":
    main()

from characters.character import Character
from items.item import Item
from rooms.room import Room
from levels.manor import manor_house

def main():
    print("You can 'quit' at any time")
    name = input("What is your name? > ")
    player = Character(name)
    print(f"You have entered the {manor_house.GetName()}")
    while True:
        current_room = manor_house.GetCurrentRoom()
        print(f"You are currently in the {current_room.GetName()}")
        if current_room.GetCharacter() is not None:
            print(f"You can see {current_room.GetCharacter().GetName()} standing here")
        if len(current_room.GetItems()) > 0:
            if len(current_room.GetItems()) == 1:
                print(f"There is {', '.join(list(map(lambda i: i.GetName(), current_room.GetItems())))} in the room")
            else:
                print(f"There are {', '.join(list(map(lambda i: i.GetName(), current_room.GetItems())))} in the room")

        print(f"You can reach the {", ".join(list(map(lambda r: r.GetName(), manor_house.GetAdjoiningRooms())))}")
        inpt = input("What would you like to do? > ")
        if inpt == "quit" or inpt == "q":
            print("I guess we're done here!")
            break
        elif inpt.startswith("go "):
            manor_house.MoveToRoom(manor_house.GetRoom(inpt.lstrip("go ")))
        elif inpt.startswith("move "):
            manor_house.MoveToRoom(manor_house.GetRoom(inpt.lstrip("move ")))
        else:
            print("I'm afraid I didn't understand")
        print("\n")


if __name__ == "__main__":
    main()

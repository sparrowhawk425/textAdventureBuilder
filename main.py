from characters.character import Character
from items.item import Item
from rooms.room import Room

def main():
    white_gloves = Item("White Gloves", False)
    spectacles = Item("Spectacles", False)
    rolling_pin = Item("Rolling Pin", False)
    apron = Item("Apron", False)
    bobby_pin = Item("Bobby Pin")

    butler = Character("Butler", [white_gloves, spectacles])
    cook = Character("Cook", [rolling_pin, apron])
    scullery_maid = Character("Scullery Maid", [bobby_pin])

    entrance_hall = Room("Entrance Hall", "A grand entrance hall with marble staircases", character=butler, items=["Decorative Vase"])
    drawing_room = Room("Drawing Room", "The drawing room", items=["Painting of a Horse"], neighbors=[entrance_hall])
    dining_room = Room("Dining Room", "The dining room with a grand banquet table", items=["Silverware"], neighbors=[entrance_hall])
    kitchen = Room("Kitchen", "The kitchen of the manor. Everything is polished to a bright shine.", character=cook, items=["Carving Knife", "Roast Beef"], neighbors=[dining_room])
    pantry = Room("Pantry", "The manor's well-stocked pantry", character=scullery_maid, items=["No Tea", "Flour", "Sugar"], neighbors=[kitchen])

    print(entrance_hall)
    print(drawing_room)
    print(dining_room)
    print(kitchen)
    print(pantry)
    while True:
        inpt = input("Are you done? [y/n]")
        if inpt == "yes" or inpt == "y":
            print("I guess we're done here!")
            break
        print("Let's keep going...")


if __name__ == "__main__":
    main()

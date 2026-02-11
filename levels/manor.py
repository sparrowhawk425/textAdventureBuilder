from characters.character import Character
from items.item import Item
from rooms.room import Room
from rooms.building import Building

# Onwed items
white_gloves = Item("White Gloves", "A pair of immaculate white gloves", can_pickup=False)
spectacles = Item("Spectacles", "A dignified pair of spectacles peek out of his breast pocket", can_pickup=False)
matchbook = Item("Matchbook", "A small book of paper matches. It's about half-empty")
rolling_pin = Item("Rolling Pin", "A non-descript wooden rolling pin", can_pickup=False)
apron = Item("Apron", "A clean white apron. It's clearly part of the uniform", can_pickup=False)
bobby_pin = Item("Bobby Pin", "A simple metal bobby pin")

# Other items
decorative_vase = Item("Decorative Vase", "A delicate porcelain vase with an intricate glaze design")
horse_painting = Item("Painting of a Horse", "An impressionist painting of a horse in mid-gallop", can_pickup=False)
grand_piano = Item("Grand Piano", "An eye-catching mahogany grand piano. It shows signs of use, but it's perfectly in tune", can_pickup=False)
flower_vase = Item("Flower Vase", "A simple vase filled with a bouquet of fresh roses")
silverware = Item("Silverware", "Shining silverware glittering brightly")
carving_knife = Item("Carving Knife", "A long, sharp knife, perfect for carving beef roasts")
roast_beef = Item("Roast Beef", "A steaming hot roast beef. It smells delectable", can_pickup=False)
no_tea = Item("No Tea", "With a thorough search, you find no tea", can_pickup=False)
flour = Item("Flour", "A bag of all-purpose wheat flour")
sugar = Item("Sugar", "A bag of granulated sugar")

# Characters
butler = Character("Butler", "An immaculately dressed butler stands at attention. His white shirt is pressed and starched and his coat and slacks are onyx black with no lint or dust to be seen",
                   [white_gloves, spectacles], ["May I be of service?", "Are you being served?", "Do you require assistance?"])
footman = Character("Footman", "A simply dressed footman. He seems anxious", [matchbook], ["Beggin' you're pardon...I'm busy at the moment"])
cook = Character("Cook", "A middle aged woman who looks well-fed, with no-nonsense attitude. She's dressed in a simple blouse and skirt with a clean white apron over them",
                 [rolling_pin, apron], ["What are you doing in my kitchen?", "Are you looking for work?"])
scullery_maid = Character("Scullery Maid", "A distracted-looking scullery maid searches the shelves. Her apron is clean, though slightly wrinkled",
                          [bobby_pin], ["Do you know where the canned tomatoes are?"])

# Rooms
entrance_hall = Room("Entrance Hall", "A grand entrance hall with marble staircases", character=butler, items=[decorative_vase])
drawing_room = Room("Drawing Room", "An elegant drawing room with stately chairs and a fine couch. The walls are covered in beautiful paintings",
                    items=[horse_painting], neighbors=[entrance_hall])
parlor = Room("Parlor", "The stately parlor for entertaining guests. In addition to several chairs, it has a grand piano and a handful of bookcases. The books don't look like they've been touched",
              character=footman, items=[grand_piano, flower_vase], neighbors=[entrance_hall])
main_hall = Room("Main Hall", "The large main hall of manor. Several doors branch off from the room. There's a balcony that runs around the perimeter of the first floor",
                 neighbors=[entrance_hall])
dining_room = Room("Dining Room", "The dining room with a grand banquet table in the center of the room. The table is set with plates and silverware and candelabras. The floors are hardwood and serving stations are set up at the side near the kitchen",
                   items=[silverware], neighbors=[main_hall, drawing_room])
kitchen = Room("Kitchen", "The kitchen of the manor. Everything is polished to a bright shine. Everything is well-used, but well maintained",
               character=cook, items=[carving_knife, roast_beef], neighbors=[dining_room])
pantry = Room("Pantry", "The manor's well-stocked pantry. It is filled with a variety of canned goods and other nonperishables", character=scullery_maid, items=[no_tea, flour, sugar], neighbors=[kitchen])

manor_house = Building("Baronial Manor", "A large manor house a couple centuries old, but well-preserved", entrance_hall)
from characters.character import Character
from items.item import Item
from rooms.room import Room
from rooms.building import Building

white_gloves = Item("White Gloves", can_pickup=False)
spectacles = Item("Spectacles", can_pickup=False)
rolling_pin = Item("Rolling Pin", can_pickup=False)
apron = Item("Apron", can_pickup=False)
bobby_pin = Item("Bobby Pin")
decorative_vase = Item("Decorative Vase")
horse_painting = Item("Painting of a Horse", can_pickup=False)
silverware = Item("Silverware")
carving_knife = Item("Carving Knife")
roast_beef = Item("Roast Beef", can_pickup=False)
no_tea = Item("No Tea", can_pickup=False)
flour = Item("Flour")
sugar = Item("Sugar")

butler = Character("Butler", [white_gloves, spectacles], ["May I be of service?", "Are you being served?", "Do you require assistance?"])
cook = Character("Cook", [rolling_pin, apron], ["What are you doing in my kitchen?", "Are you looking for work?"])
scullery_maid = Character("Scullery Maid", [bobby_pin], ["Do you know where the canned tomatoes are?"])

entrance_hall = Room("Entrance Hall", "A grand entrance hall with marble staircases", character=butler, items=[decorative_vase])
drawing_room = Room("Drawing Room", "The drawing room", items=[horse_painting], neighbors=[entrance_hall])
dining_room = Room("Dining Room", "The dining room with a grand banquet table", items=[silverware], neighbors=[entrance_hall])
kitchen = Room("Kitchen", "The kitchen of the manor. Everything is polished to a bright shine.", character=cook, items=[carving_knife, roast_beef], neighbors=[dining_room])
pantry = Room("Pantry", "The manor's well-stocked pantry", character=scullery_maid, items=[no_tea, flour, sugar], neighbors=[kitchen])

manor_house = Building("Baronial Manor", entrance_hall)
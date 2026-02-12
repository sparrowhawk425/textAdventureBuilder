from characters.character import Character
from characters.character import give_item
from characters.goal import Goal
from characters.goal import build_predicate
from items.item import Item
from rooms.room import Room
from rooms.building import Building

from characters.constants import player

# Onwed items
white_gloves = Item("White Gloves", "A pair of immaculate white gloves", can_pickup=False)
spectacles = Item("Spectacles", "A dignified pair of spectacles peek out of his breast pocket. The lens is clearly smudged", can_pickup=False)
guest_bedroom_key = Item("Guest Bedroom Key", "A key to the guest bedroom", can_pickup=False)
matchbook = Item("Matchbook", "A small book of paper matches. It's about half-empty")
rolling_pin = Item("Rolling Pin", "A non-descript wooden rolling pin", can_pickup=False)
apron = Item("Apron", "A clean white apron. It's clearly part of the uniform", can_pickup=False)
bobby_pin = Item("Bobby Pin", "A simple metal bobby pin", can_pickup=False)
pocket_hankerchief = Item("Pocket Hankerchief", "A simple clean white pocket hankerchief. It's not monogrammed")
ledger = Item("Ledger", "A book filled with records of the manor's finances", can_pickup=False)
corkscrew = Item("Corkscrew", "A simple but effective corkscrew for uncorking wine bottles")

# Other items
decorative_vase = Item("Decorative Vase", "A delicate porcelain vase with an intricate glaze design")
horse_painting = Item("Painting of a Horse", "An impressionist painting of a horse in mid-gallop", can_pickup=False)
grand_piano = Item("Grand Piano", "An eye-catching mahogany grand piano. It shows signs of use, but it's perfectly in tune", can_pickup=False)
flower_vase = Item("Flower Vase", "A simple vase filled with a bouquet of fresh roses")
cocktail_glass = Item("Cocktail Glass", "A crystal cocktail glass for martinis or other mixed drinks")
silverware = Item("Silverware", "Shining silverware glittering brightly")
carving_knife = Item("Carving Knife", "A long, sharp knife, perfect for carving beef roasts")
roast_beef = Item("Roast Beef", "A steaming hot roast beef. It smells delectable", can_pickup=False)
no_tea = Item("No Tea", "With a thorough search, you find no tea", can_pickup=False)
flour = Item("Flour", "A bag of all-purpose wheat flour")
sugar = Item("Sugar", "A bag of granulated sugar")
mug = Item("Mug", "A sturdy mug for beer or perhaps stronger stuff")
pocket_knife = Item("Pocket Knife", "A small pocket knife that flips open. It's worn, but the blade is sharp")
firewood = Item("Firewood", "A sturdy block of firewood, cut and ready to be burned")
makeup_kit = Item("Makeup Kit", "A makeup kit with blush, eyeliner, lipstick and application pads")
bar_of_soap = Item("Bar of Soap", "A fragrant bar of soap for washing hands")
jar_of_tomatoes = Item("Jar of Tomatoes", "A sealed mason jar filled with canned tomatoes")
wine_bottle = Item("Wine Bottle", "A dusty bottle of wine from an excellent vintage")


# Characters
butler = Character("Butler", "An immaculately dressed butler stands at attention. His white shirt is pressed and starched and his coat and slacks are onyx black with no lint or dust to be seen",
                   [white_gloves, spectacles, guest_bedroom_key], ["May I be of service?", "Are you being served?", "Do you require assistance?"])
footman = Character("Footman", "A simply dressed footman. He seems anxious", [matchbook], ["Beggin' you're pardon...I'm busy at the moment"])
cook = Character("Cook", "A middle aged woman who looks well-fed, with no-nonsense attitude. She's dressed in a simple blouse and skirt with a clean white apron over them",
                 [rolling_pin, apron], ["What are you doing in my kitchen?", "Are you looking for work?"])
scullery_maid = Character("Scullery Maid", "A distracted-looking scullery maid searches the shelves. Her apron is clean, though slightly wrinkled",
                          [bobby_pin], ["Do you know where the canned tomatoes are?"])
valet = Character("Valet", "The baron's gentleman. He's well-dressed and ready to answer the Baron's every beck and call", [pocket_hankerchief], ["Pleased to make your acquaintance"])
housekeeper = Character("Housekeeper", "The manor's housekeeper. Her dress is modest, black with a white apron over top.", [ledger], ["Sorry, but this isn't the place for you"])
sommelier = Character("Sommelier", "The Baron's personal sommelier, who ensures the Baron is only served the best wines and spirits", [corkscrew], ["This is all far too expensive for you"])

# Rooms
entrance_hall = Room("Entrance Hall", "A grand entrance hall with marble staircases", character=butler, items=[decorative_vase])
drawing_room = Room("Drawing Room", "An elegant drawing room with stately chairs and a fine couch. The walls are covered in beautiful paintings",
                    items=[horse_painting], neighbors=[entrance_hall])
parlor = Room("Parlor", "The stately parlor for entertaining guests. In addition to several chairs, it has a grand piano and a handful of bookcases. The books don't look like they've been touched",
              character=footman, items=[grand_piano, flower_vase], neighbors=[entrance_hall])
great_hall = Room("Great Hall", "The large main hall of manor. Several doors branch off from the room. There's a balcony that runs around the perimeter of the first floor",
                 neighbors=[entrance_hall])
ballroom = Room("Ballroom", "The grand ballroom of the manor. It has a large dance floor in the middle of the room, with small tables scattered around the edges for cocktails and conversation. There's a small orchestra pit to one side for the musicians",
                items=[cocktail_glass], neighbors=[great_hall, parlor])
dining_room = Room("Dining Room", "The dining room with a grand banquet table in the center of the room. The table is set with plates and silverware and candelabras. The floors are hardwood and serving stations are set up at the side near the kitchen",
                   items=[silverware], neighbors=[great_hall, drawing_room])
kitchen = Room("Kitchen", "The kitchen of the manor. Everything is polished to a bright shine. Everything is well-used, but well maintained",
               character=cook, items=[carving_knife, roast_beef], neighbors=[dining_room])
pantry = Room("Pantry", "The manor's well-stocked pantry. It is filled with a variety of canned goods and other nonperishables", character=scullery_maid, items=[no_tea, flour, sugar], neighbors=[kitchen])
servants_hall = Room("Servant's Hall", "The modest servant's hall of the manor. It's not flashy, but it is clean and well-kept", valet, items=[mug, pocket_knife], neighbors=[kitchen])
servants_quarters = Room("Servant's Quarters", "The living and sleeping quarters for the live-in staff. The wood stove in the center keeps it homey and warm.",
                         housekeeper, items=[firewood], neighbors=[servants_hall])
cellar = Room("Cellar", "The manor's large cellar, used as a storage area for seasonal furniture and other odds and ends", neighbors=[servants_hall])
root_cellar = Room("Root Cellar", "The root cellar for storing root vegetables and other food items in a stable environment", items=[jar_of_tomatoes], neighbors=[cellar])
wine_cellar = Room("Wine Cellar", "The manor's well-stocked wine cellar. It's filled with kegs of beer along with bottles and casks of various wines. I think there's a cask of Amontillado somewhere around here",
                   sommelier, items=[wine_bottle], neighbors=[cellar])
balcony = Room("Balcony", "The first floor balcony that rings the Great Hall. There are several bedrooms and the like accessible from here", neighbors=[entrance_hall])
powder_room = Room("Powder Room", "The ladies' powder room. It colorfully decorated and contains all the luxuries a lady might need in privacy", items=[makeup_kit], neighbors=[balcony])
guest_bathroom = Room("Guest Bathroom", "A public bathroom for use by the guests", items=[bar_of_soap], neighbors=[balcony])
guest_bedroom = Room("Guest Bedroom", "One of several guest bedrooms in the manor. It is furnished simply, but everything is well-made", neighbors=[balcony])

# conservatory, gallery, study, closet, walk-in closet, laundry room, cloakroom, attic, studio, observatory, solarium, master bedroom

# Goals
butler.AddGoal(Goal(butler, [("If you insist, I could really use a cloth to clean my spectacles", build_predicate(butler.HasItem, pocket_hankerchief))], ("You may visit the guest bedroom", give_item), (butler, player, guest_bedroom_key)))
scullery_maid.AddGoal(Goal(scullery_maid, [("I'm looking for some canned tomatoes", build_predicate(scullery_maid.HasItem, jar_of_tomatoes))], ("You can have this extra bobby pin", give_item), (scullery_maid, player, bobby_pin)))

manor_house = Building("Baronial Manor", "A large manor house a few centuries old, but well-preserved", entrance_hall)
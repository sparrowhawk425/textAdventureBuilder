from characters.character import Character
from characters.character import give_item
from characters.goal import Goal
from characters.goal import build_predicate
from items.item import Item
from rooms.room import Room
from rooms.room import Door
from rooms.building import Building

from characters.player import player
from characters.player import win

# Owned Items

# Butler
white_gloves = Item("White Gloves", "A pair of immaculate white gloves", can_pickup=False)
spectacles = Item("Spectacles", "A dignified pair of spectacles peek out of his breast pocket. The lens is clearly smudged", can_pickup=False)
guest_bedroom_key = Item("Guest Bedroom Key", "A key to the guest bedroom", can_pickup=False)

# Footman
matchbook = Item("Matchbook", "A small book of paper matches. It's about half-empty")
servants_quarters_key = Item("Servant's Quarters Key", "A key to the Servant's Quarters", can_pickup=False)

# Cook
rolling_pin = Item("Rolling Pin", "A non-descript wooden rolling pin", can_pickup=False)
apron = Item("Apron", "A clean white apron. It's clearly part of the uniform", can_pickup=False)

# Scullery maid
bobby_pin = Item("Bobby Pin", "A simple metal bobby pin", can_pickup=False)

# Valet
pocket_hankerchief = Item("Pocket Hankerchief", "A simple clean white pocket hankerchief. It's not monogrammed")

# Housekeeper
ledger = Item("Ledger", "A book filled with records of the manor's finances", can_pickup=False)
study_key = Item("Study Key", "A key to the Study", can_pickup=False)

# Sommelier
corkscrew = Item("Corkscrew", "A simple but effective corkscrew for uncorking wine bottles")

# Baron
solarium_key = Item("Solarium Key", "A key to the private Solarium", can_pickup=False)


patio_key = Item("Patio Key", "A key to the Patio door")


# Room Items

# Entrance Hall
decorative_vase = Item("Decorative Vase", "A delicate porcelain vase with an intricate glaze design")

# Drawing Room
horse_painting = Item("Painting of a Horse", "An impressionist painting of a horse in mid-gallop", can_pickup=False)

# Parlor
grand_piano = Item("Grand Piano", "An eye-catching mahogany grand piano. It shows signs of use, but it's perfectly in tune", can_pickup=False)
flower_vase = Item("Flower Vase", "A simple vase filled with a bouquet of fresh roses")

# Ballroom
cocktail_glass = Item("Cocktail Glass", "A crystal cocktail glass for martinis or other mixed drinks")


wine_glass = Item("Wine Glass", "A crystal wine glass, perfect for airing out an excellent vintage")

# Dining Room
silverware = Item("Silverware", "Shining silverware glittering brightly")

# Kitchen
carving_knife = Item("Carving Knife", "A long, sharp knife, perfect for carving beef roasts")
roast_beef = Item("Roast Beef", "A steaming hot roast beef. It smells delectable", can_pickup=False)

# Pantry
no_tea = Item("No Tea", "With a thorough search, you find no tea", can_pickup=False)
flour = Item("Flour", "A bag of all-purpose wheat flour")
sugar = Item("Sugar", "A bag of granulated sugar")

# Servant's Hall
mug = Item("Mug", "A sturdy mug for beer or perhaps stronger stuff")
pocket_knife = Item("Pocket Knife", "A small pocket knife that flips open. It's worn, but the blade is sharp")

# Root Cellar
jar_of_tomatoes = Item("Jar of Tomatoes", "A sealed mason jar filled with canned tomatoes")

# Wine Cellar
wine_bottle = Item("Wine Bottle", "A dusty bottle of wine from an excellent vintage")

# Servant's Quarters
firewood = Item("Firewood", "A sturdy block of firewood, cut and ready for the stove")

# Laundry Room
wallet = Item("Wallet", "Nobody's wallet")
mop = Item("Mop", "A mop that's wedging the door shut")

# Powder Room
makeup_kit = Item("Makeup Kit", "A makeup kit with blush, eyeliner, lipstick and application pads")

# Guest Bathroom
bar_of_soap = Item("Bar of Soap", "A fragrant bar of soap for washing hands")

# Linen Closet
towel = Item("Towel", "A bath towel")
bedsheet = Item("Bedsheet", "A king-size bedsheet")

# Gardens
watering_can = Item("Watering Can", "A metal watering can")
step_ladder = Item("Step Ladder", "A short step ladder for reaching high places")


# Characters
butler = Character("Butler", "An immaculately dressed butler stands at attention. His white shirt is pressed and starched and his coat and slacks are onyx black with no lint or dust to be seen",
                   [white_gloves, spectacles, guest_bedroom_key], ["May I be of service?", "Are you being served?", "Do you require assistance?"])
footman = Character("Footman", "A simply dressed footman. He seems anxious", [matchbook, servants_quarters_key], ["Beggin' you're pardon...I'm busy at the moment"])
cook = Character("Cook", "A middle aged woman who looks well-fed, with no-nonsense attitude. She's dressed in a simple blouse and skirt with a clean white apron over them",
                 [rolling_pin, apron], ["What are you doing in my kitchen?", "Are you looking for work?"])
scullery_maid = Character("Scullery Maid", "A distracted-looking scullery maid searches the shelves. Her apron is clean, though slightly wrinkled",
                          [bobby_pin], ["Do you know where the canned tomatoes are?", "What was I doing?"])
valet = Character("Valet", "The baron's gentleman. He's well-dressed and ready to answer the Baron's every beck and call", [pocket_hankerchief], ["Pleased to make your acquaintance"])
housekeeper = Character("Housekeeper", "The manor's housekeeper. Her dress is modest, black with a white apron over top.", [ledger, study_key], ["Sorry, but this isn't the place for you"])
sommelier = Character("Sommelier", "The Baron's personal sommelier, who ensures the Baron is only served the best wines and spirits", [corkscrew], ["This is all far too expensive for you"])
baron = Character("Baron", "The Baron and owner of the manor and surrounding land. He has an imperious air and seems to be in a foul mood", items=[solarium_key],
                  talk_lines=["I'm very busy...", "Who do you think you are?"])
gardener = Character("Gardener", "The manor's head gardener. He's dressed in sturdy outdoor gear", items=[], talk_lines=["These plants won't water themselves", "Where did I..."])
curator = Character("Curator", "The Baron's art curator", items=[], talk_lines=["Are you here to see the Baron's collection?", "Do you like it?"])
governess = Character("Governess", "The governess for the Baron's children", items=[], talk_lines=["How did you get in here?", "I haven't seen you before..."])
groundskeeper = Character("Groundskeeper", "The groundskeeper of the estate. Everything outside the manor house is his domain. He takes his job very seriously",
                          items=[], talk_lines=["This place is a lot of work, but you have to admire it"])

# Rooms
entrance_hall = Room("Entrance Hall", "A grand entrance hall with marble staircases leading up to the balcony overlooking the Great Hall",
                     character=butler, items=[decorative_vase])
cloakroom = Room("Cloakroom", "A modest cloakroom to store visitors coats and hats", neighbors=[entrance_hall])
drawing_room = Room("Drawing Room", "An elegant drawing room with stately chairs and a fine couch. The walls are covered in beautiful paintings",
                    items=[horse_painting], neighbors=[entrance_hall])
parlor = Room("Parlor", "The stately parlor for entertaining guests. In addition to several chairs, it has a grand piano and a handful of bookcases. The books don't look like they've been touched",
              character=footman, items=[grand_piano, flower_vase], neighbors=[entrance_hall])
great_hall = Room("Great Hall", "The large main hall of manor. Several doors branch off from the room. There's a balcony that runs around the perimeter of the first floor",
                 neighbors=[entrance_hall])
ballroom = Room("Ballroom", "The grand ballroom of the manor. It has a large dance floor in the middle of the room, with small tables scattered around the edges for cocktails and conversation. There's a small orchestra pit to one side for the musicians",
                items=[cocktail_glass], neighbors=[great_hall, parlor])
study = Room("Study", "The Baron's private study. It's well-furnished as a comfortable place to relax with close friends or to work quietly and undisturbed", character=baron,
             items=[], neighbors=[])
study.AddNeighbor(great_hall, Door(study, great_hall, is_locked=True, key=study_key))
study.AddNeighbor(ballroom, Door(study, ballroom, is_locked=True, key=study_key))
dining_room = Room("Dining Room", "The dining room with a grand banquet table in the center of the room. The table is set with plates and silverware and candelabras. The floors are hardwood and serving stations are set up at the side near the kitchen",
                   items=[silverware], neighbors=[great_hall, drawing_room])
kitchen = Room("Kitchen", "The kitchen of the manor. Everything is polished to a bright shine. Everything is well-used, but well maintained",
               character=cook, items=[carving_knife, roast_beef], neighbors=[dining_room])
pantry = Room("Pantry", "The manor's well-stocked pantry. It is filled with a variety of canned goods and other nonperishables", character=scullery_maid,
              items=[no_tea, flour, sugar], neighbors=[kitchen])
servants_hall = Room("Servant's Hall", "The modest servant's hall of the manor. It's not flashy, but it is clean and well-kept", valet, items=[mug, pocket_knife],
                     neighbors=[kitchen])
servants_quarters = Room("Servant's Quarters", "The living and sleeping quarters for the live-in staff. The wood stove in the center keeps it homey and warm.",
                         housekeeper, items=[firewood], neighbors=[])
servants_quarters.AddNeighbor(servants_hall, Door(servants_quarters, servants_hall, is_locked=True, key=servants_quarters_key))
laundry_room = Room("Laundry Room", "A large laundry room for washing the manor's laundry. It has relics of the past alongside more modern washing equipment",
                    items=[wallet, mop], neighbors=[])
laundry_room.AddNeighbor(servants_hall, Door(laundry_room, servants_hall, is_locked=True, key=mop, unlock_str="The mop is no longer blocking the door", locked_str="Something is blocking the door"))
cellar = Room("Cellar", "The manor's large cellar, used as a storage area for seasonal furniture and other odds and ends", neighbors=[servants_hall])
root_cellar = Room("Root Cellar", "The root cellar for storing root vegetables and other food items in a stable environment", items=[jar_of_tomatoes],
                   neighbors=[cellar])
wine_cellar = Room("Wine Cellar", "The manor's well-stocked wine cellar. It's filled with kegs of beer along with bottles and casks of various wines. I think there's a cask of Amontillado somewhere around here",
                   sommelier, items=[wine_bottle], neighbors=[cellar])
balcony = Room("Balcony", "The first floor balcony that rings the Great Hall. There are several bedrooms and other rooms accessible from here", neighbors=[entrance_hall])
powder_room = Room("Powder Room", "The ladies' powder room. It colorfully decorated and contains all the luxuries a lady might need in privacy", items=[makeup_kit],
                   neighbors=[balcony])
guest_bathroom = Room("Guest Bathroom", "A public bathroom for use by the guests", items=[bar_of_soap], neighbors=[balcony])
guest_bedroom = Room("Guest Bedroom", "One of several guest bedrooms in the manor. It is furnished simply, but everything is well-made", neighbors=[])
guest_bedroom.AddNeighbor(balcony, Door(guest_bedroom, balcony, is_locked=True, key=guest_bedroom_key))
walk_in_closet = Room("Walk-in Closet", "A spacious walk-in closet. It has a laundry chute in the corner, though the handle seems to be broken. You might be able to open it with something thin and sturdy",
                      neighbors=[guest_bedroom])
walk_in_closet.AddNeighbor(laundry_room, Door(walk_in_closet, laundry_room, is_one_way=True, is_locked=True, key=bobby_pin,
                                              unlock_str="You push the pin through the hole and the door opens", locked_str="You need something small and thin to release the lock mechanism"))
linen_closet = Room("Linen Closet", "A sizable linen closet for storing bed linens and bath towels", items=[towel, bedsheet], neighbors=[balcony])
observatory = Room("Observatory", "The manor's observatory with a telescope and large window for viewing the night sky", items=[], neighbors=[balcony])
back_hall = Room("Back Hall", "The main hall at the rear of the manor", items=[], neighbors=[great_hall, servants_hall, balcony])
conservatory = Room("Conservatory", "The manor's conservatory, filled with potted plants for the Baron's enjoyment in the colder months", character=gardener, items=[],
                    neighbors=[back_hall])
gallery = Room("Gallery", "A modest art gallery showing off some of the Baron's finest paintings and statues", character=curator, items=[], neighbors=[back_hall])
studio = Room("Studio", "A modest art studio, currently used mostly for storage, but clearly it was used by prior denizens of the manor", items=[], neighbors=[back_hall, gallery])
solarium = Room("Solarium", "The manor's private space for the Baron and his family, it is well-furnished and comfortable, though you feel uncomfortable encroaching here. There's a trap door in the ceiling, out of easy reach",
                character=governess, items=[], neighbors=[])
solarium.AddNeighbor(balcony, Door(solarium, balcony, is_locked=True, key=solarium_key))
attic = Room("Attic", "The manor's attic. It is cluttered with odds and ends accumulated from many generations passing through the manor's halls", items=[], neighbors=[])
attic.AddNeighbor(solarium, Door(attic, solarium, is_locked=True, key=step_ladder, unlock_str="You used the Step Ladder to reach door", locked_str="You need something to reach the door"))
master_bedroom = Room("Master Bedroom", "The master bedroom, where the Baron sleeps. A breeze blows in from the window overlooking the gardens. The furnishings are sumptuous and they seem to be asking 'What are you doing here?'",
                      items=[], neighbors=[solarium])
patio = Room("Patio", "The back patio of the manor. It has some tables and chairs for guests to enjoy the outdoors, while still sheltered from the elements",
             items=[patio_key], neighbors=[])
patio.AddNeighbor(back_hall, Door(patio, back_hall, is_locked=True, key=patio_key))
gardens = Room("Gardens", "The sprawling gardens of the estate, overlooked from the patio. The gardens are verdant and well-maintained by the gardeners and groundskeeper",
               character=groundskeeper, items=[watering_can, step_ladder], neighbors=[patio])
master_bedroom.AddNeighbor(gardens, Door(master_bedroom, gardens, is_one_way=True, is_locked=True, key=bedsheet,
                                         unlock_str="You wind the bedsheet around the bedpost and throw the twisted end out the open window",
                                         locked_str="It's a long way down to the Gardens. You'll need something to climb down"))

# Goals
butler.AddGoal(Goal(butler, 
                    [("If you insist, I could really use a cloth to clean my spectacles", build_predicate(butler.HasItem, pocket_hankerchief))],
                    ("You may visit the guest bedroom", give_item), (butler, player, guest_bedroom_key)))
scullery_maid.AddGoal(Goal(scullery_maid,
                           [("I'm looking for some canned tomatoes", build_predicate(scullery_maid.HasItem, jar_of_tomatoes))],
                           ("You can have this extra bobby pin", give_item), (scullery_maid, player, bobby_pin)))
gardener.AddGoal(Goal(gardener,
                      [("I'm supposed to be watering the plants, but I misplaced my watering can", build_predicate(gardener.HasItem, watering_can))],
                      ("<Something something>", give_item), (gardener, player, "")))

player.AddGoal(Goal(player,
                    [("I lost my wallet somewhere in the manor", build_predicate(player.HasItem, wallet))],
                    ("I'll have everything I need", win), (player)))

manor_house = Building("Baronial Manor", "A large manor house a few centuries old, but well-preserved", entrance_hall, player)
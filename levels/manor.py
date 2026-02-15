from characters.character import Character
from characters.character import give_item
from characters.goal import HaveItemsGoal
from items.item import Item
from rooms.room import Room
from rooms.room import Door
from rooms.building import Building

from characters.player import player
from characters.player import win

# Owned Items

# Butler
white_gloves = Item("White Gloves", "A pair of immaculate white gloves", can_take=False)
spectacles = Item("Spectacles", "A dignified pair of spectacles peek out of his breast pocket. The lens is clearly smudged", can_take=False)
guest_bedroom_key = Item("Guest Bedroom Key", "A key to the guest bedroom", can_take=False)

# Footman
matchbook = Item("Matchbook", "A small book of paper matches. It's about half-empty", can_take=False)
servants_quarters_key = Item("Servant's Quarters Key", "A key to the Servant's Quarters", can_take=False)

# Cook
rolling_pin = Item("Rolling Pin", "A non-descript wooden rolling pin", can_take=False)
apron = Item("Apron", "A clean white apron. It's clearly part of the uniform", can_take=False)
wine_glass = Item("Wine Glass", "A crystal wine glass, perfect for airing out an excellent vintage", can_take=False)

# Scullery maid
bobby_pin = Item("Bobby Pin", "A simple metal bobby pin", can_take=False)

# Valet
pocket_handkerchief = Item("Pocket Handkerchief", "A simple clean white pocket handkerchief. It's not monogrammed", can_take=False)

# Housekeeper
ledger = Item("Ledger", "A book filled with records of the manor's finances", can_take=False)
study_key = Item("Study Key", "A key to the Study", can_take=False)

# Sommelier
wine_bottle = Item("Wine Bottle", "A dusty bottle of wine from an excellent vintage", can_take=False)

# House Maid
root_cellar_key = Item("Root Cellar Key", "A key to the Root Cellar", can_take=False)

# Baron
solarium_key = Item("Solarium Key", "A key to the private Solarium", can_take=False)
unstrung_bow = Item("Unstrung Bow", "A great longbow, currently unstrung. Nobody can string it", can_take=False)

# Curator
hip_flask = Item("Hip Flask", "A hip flask with a strong-smelling liquid inside", can_take=False)

# Gardener
potted_plant = Item("Potted Plant", "A small potted plant. The air feels a little fresher, just being near it", can_take=False)

# Governess
needle_and_thread = Item("Needle and Thread", "Some needle and thread, perfect for sewing up small holes in garments", can_take=False)
monogrammed_handkerchief = Item("Monogrammed Handkerchief", "Nobody's supposed to have this")

# Groundskeeper
tobacco_pouch = Item("Tobacco Pouch", "A pouch filled with pipe tobacco", can_take=False)



# Room Items

# Entrance Hall
decorative_vase = Item("Decorative Vase", "A delicate porcelain vase with an intricate glaze design")

# Cloakroom
jaunty_hat = Item("Jaunty Hat", "A hat in the height of fashion. You're lucky nobody's claimed it")
overcoat = Item("Overcoat", "A heavy overcoat to keep off the rain. Why isn't this in the Overcoatroom?")

# Drawing Room
horse_painting = Item("Painting of a Horse", "An impressionist painting of a horse in mid-gallop", can_take=False)
shot_glass = Item("Shot Glass", "A whiskey shot glass")

# Parlor
grand_piano = Item("Grand Piano", "An eye-catching mahogany grand piano. It shows signs of use, but it's perfectly in tune", can_take=False, cant_pick_it_up_lines=["It's too big", "It's too heavy", "It's huge, what did you expect?", "Do you think you can fit that in your pocket?"])
flower_vase = Item("Flower Vase", "A simple vase filled with a bouquet of fresh roses")

# Ballroom
cocktail_glass = Item("Cocktail Glass", "A crystal cocktail glass for martinis or other mixed drinks")

# Dining Room
silverware = Item("Silverware", "Shining silverware glittering brightly")

# Kitchen
carving_knife = Item("Carving Knife", "A long, sharp knife, perfect for carving beef roasts")
roast_beef = Item("Roast Beef", "A steaming hot roast beef. It smells delectable", can_take=False)
dinner_menu = Item("Dinner Menu", "Tonight's dinner menu, written by the cook")

# Pantry
no_tea = Item("No Tea", "With a thorough search, you find no tea", can_take=False)
flour = Item("Flour", "A bag of all-purpose wheat flour")
sugar = Item("Sugar", "A bag of granulated sugar")

# Servant's Hall
mug = Item("Mug", "A sturdy mug for beer or perhaps stronger stuff")
pocket_knife = Item("Pocket Knife", "A small pocket knife that flips open. It's worn, but the blade is sharp")

# Cellar
watering_can = Item("Watering Can", "A metal watering can")
upholstered_chair = Item("Upholstered Chair", "A fancy upholstered chair, not currently 'in'", can_take=False)
lawn_chair = Item("Lawn Chair", "The weather is apparently a little too nippy for the Baron to be enjoying it", can_take=False)
cleaning_rag = Item("Cleaning Rag", "A discarded cleaning rag. It still looks clean")

# Root Cellar
jar_of_tomatoes = Item("Jar of Tomatoes", "A sealed mason jar filled with canned tomatoes")

# Wine Cellar
corkscrew = Item("Corkscrew", "A simple but effective corkscrew for uncorking wine bottles")

# Servant's Quarters
firewood = Item("Firewood", "A sturdy block of firewood, cut and ready for the stove")

# Laundry Room
wallet = Item("Wallet", "Nobody's claimed this wallet")
mop = Item("Mop", "A mop that's wedging the door shut")

# Powder Room
makeup_kit = Item("Makeup Kit", "A makeup kit with blush, eyeliner, lipstick and application pads")
lacquer = Item("Lacquer", "A bottle of lacquer for sealing and protecting delicate objects")

# Guest Bathroom
bar_of_soap = Item("Bar of Soap", "A fragrant bar of soap for washing hands")

# Linen Closet
towel = Item("Towel", "A bath towel")
bedsheet = Item("Bedsheet", "A king-size bedsheet")

# Solarium
smoking_pipe = Item("Smoking Pipe", "A elegant gentleman's smoking pipe. Don't worry, it's not currently smoking")

# Conservatory
trowel = Item("Trowel", "A small trowel for digging in the dirt")

# Studio
chalice = Item("Chalice", "A fancy crystal chalice collecting dust")

# Patio
patio_key = Item("Patio Key", "A key to the Patio door")

# Gardens
step_ladder = Item("Step Ladder", "A short step ladder for reaching high places")
bucket_of_water = Item("Bucket of Water", "A bucket half-full of water")
mushrooms = Item("Mushrooms", "Some mushrooms found growing under the hedge. I feel so silly, I've been ignoring them")

# Attic
statuette = Item("Statuette", "A small decorative statuette. Nobody filled it with microfilm")
rocking_horse = Item("Rocking Horse", "An old, dusty child's rocking horse", can_take=False)
letters = Item("Letters", "A stack of old letters. Correspondence of previous Barons, neglected and forgotten")
portrait = Item("Portrait", "A hideous portrait of what is--probably--a decrepit old man", can_take=False)
old_hat = Item("Old Hat", "A dusty hat in a very dated style. How trite")
revolution = Item("Revolution", "There are some who argued the Attic should be beneath the manor. Fortunately, the matter was revolved", can_take=False)


# Characters
butler = Character("Butler", "An immaculately dressed butler stands at attention. His white shirt is pressed and starched and his coat and slacks are onyx black with no lint or dust to be seen",
                   [white_gloves, spectacles, guest_bedroom_key], ["May I be of service?", "Are you being served?", "Do you require assistance?"])
footman = Character("Footman", "A simply dressed footman. He seems anxious", [matchbook, servants_quarters_key], ["Beggin' you're pardon...I'm busy at the moment"])
cook = Character("Cook", "A middle aged woman who looks well-fed, with no-nonsense attitude. She's dressed in a simple blouse and skirt with a clean white apron over them",
                 [rolling_pin, apron, wine_glass], ["What are you doing in my kitchen?", "Are you looking for work?"])
scullery_maid = Character("Scullery Maid", "A distracted-looking scullery maid searches the shelves. Her apron is clean, though slightly wrinkled",
                          [bobby_pin], ["Do you know where the canned tomatoes are?", "What was I doing?"])
valet = Character("Valet", "The baron's gentleman. He's well-dressed and ready to answer the Baron's every beck and call", [pocket_handkerchief], ["Pleased to make your acquaintance"])
housekeeper = Character("Housekeeper", "The manor's housekeeper. Her dress is modest, black with a white apron over top.", [ledger, study_key], ["Sorry, but this isn't the place for you"])
sommelier = Character("Sommelier", "The Baron's personal sommelier, who ensures the Baron is only served the best wines and spirits", [wine_bottle], ["This is all far too expensive for you"])
house_maid = Character("House Maid", "A frantic house maid scrubbing fruitlessly at dirt on the window", items=[root_cellar_key],
                       talk_lines=["Why won't this stain come out? Oh, are you talking to me?", "Scrub, scrub, scrub...Sorry, you were saying?"])
baron = Character("Baron", "The Baron and owner of the manor and surrounding land. He has an imperious air and seems to be in a foul mood, though you're not certain he has any others...", items=[solarium_key, unstrung_bow],
                  talk_lines=["I'm very busy...", "Who do you think you are?"])
gardener = Character("Gardener", "The manor's head gardener. He's dressed in sturdy outdoor gear with an array of tools poking out of his overalls", items=[potted_plant], talk_lines=["These plants won't water themselves", "Where did I..."])
curator = Character("Curator", "The Baron's art curator who maintains the manor's collection of art and antiquities that the Baron completely deserves to own", items=[hip_flask], talk_lines=["Are you here to see the Baron's collection?", "Do you like what you see?"])
governess = Character("Governess", "The governess for the Baron's children. Her dress is quite fancy and she clearly works hard on her image",
                      items=[monogrammed_handkerchief, needle_and_thread], talk_lines=["How did you get in here?", "I haven't seen you before...", "Do you he'll notice..."])
groundskeeper = Character("Groundskeeper", "The groundskeeper of the estate. Everything outside the manor house is his domain. He takes his job very seriously",
                          items=[tobacco_pouch], talk_lines=["This place is a lot of work, but you have to admire it"])

# Rooms
entrance_hall = Room("Entrance Hall", "A grand entrance hall with marble staircases leading up to the balcony overlooking the Great Hall",
                     character=butler, items=[decorative_vase])
cloakroom = Room("Cloakroom", "A modest cloakroom to store visitors coats and hats", items=[jaunty_hat, overcoat], neighbors=[entrance_hall])
drawing_room = Room("Drawing Room", "An elegant drawing room with stately chairs and a fine couch. The walls are covered in beautiful paintings",
                    items=[horse_painting, shot_glass], neighbors=[entrance_hall])
parlor = Room("Parlor", "The stately parlor for entertaining guests. In addition to several chairs, it has a grand piano and a handful of bookcases. The books don't look like they've been touched",
              character=footman, items=[grand_piano, flower_vase], neighbors=[entrance_hall])
great_hall = Room("Great Hall", "The large main hall of manor. Several doors branch off from the room. There's a balcony that runs around the perimeter of the first floor",
                 neighbors=[entrance_hall])
ballroom = Room("Ballroom", "The grand ballroom of the manor. It has a large dance floor in the middle of the room, with small tables scattered around the edges for cocktails and conversation. There's a small orchestra pit to one side for the musicians",
                items=[cocktail_glass], neighbors=[great_hall, parlor])
study = Room("Study", "The Baron's private study. It's well-furnished and a comfortable place to relax with close friends or to work quietly and...undisturbed", character=baron,
             items=[], neighbors=[])
study.AddNeighbor(great_hall, Door(study, great_hall, is_locked=True, key=study_key))
study.AddNeighbor(ballroom, Door(study, ballroom, is_locked=True, key=study_key))
dining_room = Room("Dining Room", "The dining room with a grand banquet table in the center of the room. The table is set with plates and silverware and candelabras. The floors are hardwood and serving stations are set up at the side near the kitchen",
                   items=[silverware], neighbors=[great_hall, drawing_room])
kitchen = Room("Kitchen", "The kitchen of the manor. Everything is polished to a bright shine. Everything is well-used, but well maintained",
               character=cook, items=[carving_knife, roast_beef, dinner_menu], neighbors=[dining_room])
pantry = Room("Pantry", "The manor's well-stocked pantry. It is filled with a variety of canned goods and other nonperishables", character=scullery_maid,
              items=[no_tea, flour, sugar], neighbors=[kitchen])
servants_hall = Room("Servant's Hall", "The modest servant's hall of the manor. It's not flashy, but it is clean and well-kept", valet, items=[mug, pocket_knife],
                     neighbors=[kitchen])
servants_quarters = Room("Servant's Quarters", "The living and sleeping quarters for the live-in staff. The wood stove in the center keeps it homey and warm. Though there is a fair amount of dust and wood ash",
                         housekeeper, items=[firewood], neighbors=[])
servants_quarters.AddNeighbor(servants_hall, Door(servants_quarters, servants_hall, is_locked=True, key=servants_quarters_key))
laundry_room = Room("Laundry Room", "A large laundry room for washing the manor's laundry. It has relics of the past alongside more modern washing equipment",
                    items=[wallet, mop], neighbors=[])
laundry_room.AddNeighbor(servants_hall, Door(laundry_room, servants_hall, is_locked=True, key=mop, unlock_str="The mop is no longer blocking the door", locked_str="Something is blocking the door"))
cellar = Room("Cellar", "The manor's large cellar, used as a storage area for seasonal furniture and other odds and ends",
              items=[watering_can, upholstered_chair, lawn_chair, cleaning_rag], neighbors=[servants_hall])
root_cellar = Room("Root Cellar", "The root cellar for storing root vegetables and other food items in a stable environment", items=[jar_of_tomatoes],
                   neighbors=[])
root_cellar.AddNeighbor(cellar, Door(root_cellar, cellar, is_locked=True, key=root_cellar_key))
wine_cellar = Room("Wine Cellar", "The manor's well-stocked wine cellar. It's filled with kegs of beer along with bottles and casks of various wines. I think there's a cask of Amontillado somewhere around here",
                   sommelier, items=[corkscrew], neighbors=[cellar])
balcony = Room("Balcony", "The first floor balcony that rings the Great Hall. There are several bedrooms and other rooms accessible from here", neighbors=[entrance_hall])
powder_room = Room("Powder Room", "The ladies' powder room. It colorfully decorated and contains all the luxuries a lady might need in privacy", items=[makeup_kit, lacquer],
                   neighbors=[balcony])
guest_bathroom = Room("Guest Bathroom", "A public bathroom for use by the guests", items=[bar_of_soap], neighbors=[balcony])
guest_bedroom = Room("Guest Bedroom", "One of several guest bedrooms in the manor. It is furnished simply, but everything is well-made", neighbors=[])
guest_bedroom.AddNeighbor(balcony, Door(guest_bedroom, balcony, is_locked=True, key=guest_bedroom_key))
walk_in_closet = Room("Walk-in Closet", "A spacious walk-in closet. It has a laundry chute in the corner, though the handle seems to be broken. You might be able to open it with something thin and sturdy",
                      neighbors=[guest_bedroom])
walk_in_closet.AddNeighbor(laundry_room, Door(walk_in_closet, laundry_room, is_one_way=True, is_locked=True, key=bobby_pin,
                                              unlock_str="You push the bobby pin through the hole and the door opens", locked_str="You need something small and thin to release the lock mechanism"))
linen_closet = Room("Linen Closet", "A sizable linen closet for storing bed linens and bath towels", items=[towel, bedsheet], neighbors=[balcony])
observatory = Room("Observatory", "The manor's observatory with a telescope and large window for viewing the night sky. The window is dirty", character=house_maid, items=[], neighbors=[balcony])
back_hall = Room("Back Hall", "The main hall at the rear of the manor. Not as ostentatious as the Entrance Hall, but it's no slouch either", items=[], neighbors=[great_hall, servants_hall, balcony])
conservatory = Room("Conservatory", "The manor's conservatory, filled with potted plants for the Baron's enjoyment in the colder months", character=gardener, items=[trowel],
                    neighbors=[back_hall])
gallery = Room("Gallery", "A modest art gallery showing off some of the Baron's finest paintings and statues", character=curator, items=[], neighbors=[back_hall])
studio = Room("Studio", "A modest art studio, currently used mostly for storage, but clearly it was used by prior denizens of the manor", items=[chalice], neighbors=[back_hall, gallery])
solarium = Room("Solarium", "The manor's private space for the Baron and his family, it is well-furnished and comfortable, though you feel uncomfortable encroaching here. There's a trap door in the ceiling, out of easy reach",
                character=governess, items=[smoking_pipe], neighbors=[])
solarium.AddNeighbor(balcony, Door(solarium, balcony, is_locked=True, key=solarium_key))
attic = Room("Attic", "The manor's attic. It is cluttered with odds and ends accumulated from many generations passing through the manor's halls",
             items=[portrait, letters, statuette, rocking_horse, old_hat, revolution], neighbors=[])
attic.AddNeighbor(solarium, Door(attic, solarium, is_locked=True, key=step_ladder, unlock_str="You used the Step Ladder to reach the door", locked_str="You need something to reach the door"))
master_bedroom = Room("Master Bedroom", "The master bedroom, where the Baron sleeps. A breeze blows in from the window overlooking the gardens. The furnishings are sumptuous and they seem to be asking 'What are you doing here?'",
                      items=[], neighbors=[solarium])
patio = Room("Patio", "The back patio of the manor. It has some tables and chairs for guests to enjoy the outdoors, while still sheltered from the elements",
             items=[patio_key], neighbors=[])
patio.AddNeighbor(back_hall, Door(patio, back_hall, is_locked=True, key=patio_key))
patio.AddNeighbor(conservatory, Door(patio, conservatory, is_locked=True, key=patio_key))
gardens = Room("Gardens", "The sprawling gardens of the estate, overlooked from the patio. The gardens are verdant and well-maintained by the gardeners and groundskeeper",
               character=groundskeeper, items=[step_ladder, bucket_of_water, mushrooms], neighbors=[patio])
master_bedroom.AddNeighbor(gardens, Door(master_bedroom, gardens, is_one_way=True, is_locked=True, key=bedsheet,
                                         unlock_str="You twist the bedsheet into a rope, tie it to the bedpost and throw the end out the open window",
                                         locked_str="It's a long way down to the Gardens. You'll need something to climb down"))

# Goals
butler.AddGoal(HaveItemsGoal(butler, 
                    ("If you insist, I could really use a cloth to clean my spectacles", [pocket_handkerchief]),
                    ("You may visit the guest bedroom", give_item, (butler, player, guest_bedroom_key))))
footman.AddGoal(HaveItemsGoal(footman,
                     ("These people get on my nerves. I need something to take the edge off", [hip_flask]),
                     ("I guess I don't need this key", give_item, (footman, player, servants_quarters_key))))
footman.AddGoal(HaveItemsGoal(footman,
                     ("I can't think...I just...I really need something to calm my nerves", [mushrooms]),
                     ("I suppose I don't need these matches...", give_item, (footman, player, matchbook))))
cook.AddGoal(HaveItemsGoal(cook,
                  ("I wish people would stop leaving glasses all around the house", [mug, cocktail_glass, shot_glass, chalice]),
                  ("You can have this clean glass, though I'll probably have to fetch it again myself...", give_item, (cook, player, wine_glass))))
scullery_maid.AddGoal(HaveItemsGoal(scullery_maid,
                           ("I'm looking for some canned tomatoes", [jar_of_tomatoes]),
                           ("You can have this extra bobby pin", give_item, (scullery_maid, player, bobby_pin))))
valet.AddGoal(HaveItemsGoal(valet,
                   ("I need to fix a few items of the Baron's but I can't find my kit", [needle_and_thread]),
                   ("I don't need this handkerchief right now", give_item, (valet, player, pocket_handkerchief))))
house_maid.AddGoal(HaveItemsGoal(house_maid, 
                        ("I really need soap and water to get this dirt out", [bar_of_soap, bucket_of_water, cleaning_rag]),
                        ("Oh, I don't even know why I have this key", give_item, (house_maid, player, root_cellar_key))))
baron.AddGoal(HaveItemsGoal(baron,
                   ("If you insist on invading my personal space, I could really use a drink",
                    [wine_bottle, corkscrew, wine_glass]),
                   ("You may visit the Solarium. I think I left my pipe up there", give_item, (baron, player, solarium_key))))
baron.AddGoal(HaveItemsGoal(baron,
                   ("I seem to have misplaced my pipe", [matchbook, tobacco_pouch, smoking_pipe]),
                   ("You can have this old bow passed down through my family. It's broken and I don't want it anymore", give_item, (baron, player, unstrung_bow))))
housekeeper.AddGoal(HaveItemsGoal(housekeeper,
                         ("This room could really use something for all the dust. The maids don't have much incentive to clean in here", [potted_plant]),
                         ("The Baron doesn't like to be disturbed, but he hates not being attended to more...", give_item, (housekeeper, player, study_key))))
sommelier.AddGoal(HaveItemsGoal(sommelier,
                       ("I'm supposed to be preparing the wine menu for tonight, but I've forgotten what the cook is serving", [dinner_menu]),
                       ("I guess you can have this...just don't open any of the bottles in here; you couldn't afford them", give_item, (sommelier, player, wine_bottle))))
gardener.AddGoal(HaveItemsGoal(gardener,
                      ("I'm supposed to be watering the plants, but I misplaced my watering can", [watering_can]),
                      ("You can have this potted plant. It's good at clearing dust from the air", give_item, (gardener, player, potted_plant))))
curator.AddGoal(HaveItemsGoal(curator,
                     ("I need something to help protect this damaged sketch by the late Baroness", [lacquer]),
                     ("You can have my flask. I keep trying to quit", give_item, (curator, player, hip_flask))))
governess.AddGoal(HaveItemsGoal(governess,
                       ("I really want to look my best", [makeup_kit]),
                       ("I think the valet dropped his sewing kit", give_item, (governess, player, needle_and_thread))))
groundskeeper.AddGoal(HaveItemsGoal(groundskeeper,
                           ("I can't find my pocket knife", [pocket_knife]),
                           ("I'll share my tobacco with you. Though the Baron's always taking my stash", give_item, (groundskeeper, player, tobacco_pouch))))


# player.AddGoal(HaveItemsGoal(player, ("I need a vase", [decorative_vase]), ("I win", win, (player, f"Congratulations! You found all your stuff. Nobody took it"))))

manor_house = Building("Baronial Manor", "A large manor house a few centuries old, but well-preserved", entrance_hall, player)
manor_house.AddPlayerGoal(HaveItemsGoal(player,
                    ("I misplaced several of my possessions somewhere in the manor. I hope nobody ran off with them",
                     [wallet, jaunty_hat, monogrammed_handkerchief, statuette, unstrung_bow]),
                    ("I'll have everything I need", win, (player, f"Congratulations {player.GetName()}! You found all your stuff. Nobody took it"))))
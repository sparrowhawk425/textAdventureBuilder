from rooms.level_builder import LevelBuilder

from characters.character import Character
from characters.goal import HaveItemsGoal
from items.item import Item
from rooms.room import Room
from rooms.room import Door
from rooms.building import Building

from functions.goals import give_item
from characters.player import Player, win


def build_manor(player: Player) -> Building:
    # Names

    # Items
    white_gloves = "White Gloves"
    spectacles = "Spectacles"
    guest_bedroom_key = "Guest Bedroom Key"
    matchbook = "Matchbook"
    servants_quarters_key = "Servant's Quarters Key"
    rolling_pin = "Rolling Pin"
    apron = "Apron"
    wine_glass = "Wine Glass"
    bobby_pin = "Bobby Pin"
    pocket_handkerchief = "Pocket Handkerchief"
    ledger = "Ledger"
    study_key = "Study Key"
    wine_bottle = "Wine Bottle"
    root_cellar_key = "Root Cellar Key"
    solarium_key = "Solarium Key"
    unstrung_bow = "Unstrung Bow"
    hip_flask = "Hip Flask"
    potted_plant = "Potted Plant"
    needle_and_thread = "Needle and Thread"
    monogrammed_handkerchief = "Monogrammed Handkerchief"
    tobacco_pouch = "Tobacco Pouch"
    decorative_vase = "Decorative Vase"
    jaunty_hat = "Jaunty Hat"
    overcoat = "Overcoat"
    horse_painting = "Painting of a Horse"
    shot_glass = "Shot Glass"
    grand_piano = "Grand Piano"
    flower_vase = "Flower Vase"
    cocktail_glass = "Cocktail Glass"
    silverware = "Silverware"
    carving_knife = "Carving Knife"
    roast_beef = "Roast Beef"
    dinner_menu = "Dinner Menu"
    no_tea = "No Tea"
    flour = "Flour"
    sugar = "Sugar"
    mug = "Mug"
    pocket_knife = "Pocket Knife"
    watering_can = "Watering Can"
    upholstered_chair = "Upholstered Chair"
    lawn_chair = "Lawn Chair"
    cleaning_rag = "Cleaning Rag"
    jar_of_tomatoes = "Jar of Tomatoes"
    corkscrew = "Corkscrew"
    firewood = "Firewood"
    wallet = "Wallet"
    mop = "Mop"
    makeup_kit = "Makeup Kit"
    lacquer = "Lacquer"
    bar_of_soap = "Bar of Soap"
    towel = "Towel"
    bedsheet = "Bedsheet"
    smoking_pipe = "Smoking Pipe"
    trowel = "Trowel"
    chalice = "Chalice"
    patio_key = "Patio Key"
    step_ladder = "Step Ladder"
    bucket_of_water = "Bucket of Water"
    mushrooms = "Mushrooms"
    statuette = "Statuette"
    rocking_horse = "Rocking Horse"
    letters = "Letters"
    portrait = "Portrait"
    old_hat = "Old Hat"
    revolution = "Revolution"

    # Characters
    butler = "Butler"
    footman = "Footman"
    cook = "Cook"
    scullery_maid = "Scullery Maid"
    valet = "Valet"
    housekeeper = "Housekeeper"
    sommelier = "Sommelier"
    house_maid = "House Maid"
    baron = "Baron"
    gardener = "Gardener"
    curator = "Curator"
    governess = "Governess"
    groundskeeper = "Groundskeeper"

    # Rooms
    entrance_hall = "Entrance Hall"
    cloakroom = "Cloakroom"
    drawing_room = "Drawing Room"
    parlor = "Parlor"
    great_hall = "Great Hall"
    ballroom = "Ballroom"
    study = "Study"
    dining_room = "Dining Room"
    kitchen = "Kitchen"
    pantry = "Pantry"
    servants_hall = "Servant's Hall"
    servants_quarters = "Servant's Quarters"
    laundry_room = "Laundry Room"
    cellar = "Cellar"
    root_cellar = "Root Cellar"
    wine_cellar = "Wine Cellar"
    balcony = "Balcony"
    powder_room = "Powder Room"
    guest_bathroom = "Guest Bathroom"
    guest_bedroom = "Guest Bedroom"
    walk_in_closet = "Walk-in Closet"
    linen_closet = "Linen Closet"
    observatory = "Observatory"
    back_hall = "Back Hall"
    conservatory = "Conservatory"
    gallery = "Gallery"
    studio = "Studio"
    solarium = "Solarium"
    attic = "Attic"
    master_bedroom = "Master Bedroom"
    patio = "Patio"
    gardens = "Gardens"
    
    # Build Manor House
    builder = LevelBuilder("Baronial Manor", "A large manor house a few centuries old, but well-preserved", player)
    # Butler
    builder.add_item(Item(white_gloves, "A pair of immaculate white gloves", can_take=False))
    builder.add_item(Item(spectacles, "A dignified pair of spectacles peek out of his breast pocket. The lens is clearly smudged", can_take=False))
    builder.add_item(Item(guest_bedroom_key, "A key to the guest bedroom", can_take=False))
    # Footman
    builder.add_item(Item(matchbook, "A small book of paper matches. It's about half-empty", can_take=False))
    builder.add_item(Item(servants_quarters_key, "A key to the Servant's Quarters", can_take=False))
    # Cook
    builder.add_item(Item(rolling_pin, "A non-descript wooden rolling pin", can_take=False))
    builder.add_item(Item(apron, "A clean white apron. It's clearly part of the uniform", can_take=False))
    builder.add_item(Item(wine_glass, "A crystal wine glass, perfect for airing out an excellent vintage", can_take=False))
    # Scullery maid
    builder.add_item(Item(bobby_pin, "A simple metal bobby pin", can_take=False))
    # Valet
    builder.add_item(Item(pocket_handkerchief, "A simple clean white pocket handkerchief. It's not monogrammed", can_take=False))
    # Housekeeper
    builder.add_item(Item(ledger, "A book filled with records of the manor's finances", can_take=False))
    builder.add_item(Item(study_key, "A key to the Study", can_take=False))
    # Sommelier
    builder.add_item(Item(wine_bottle, "A dusty bottle of wine from an excellent vintage", can_take=False))
    # House Maid
    builder.add_item(Item(root_cellar_key, "A key to the Root Cellar", can_take=False))
    # Baron
    builder.add_item(Item(solarium_key, "A key to the private Solarium", can_take=False))
    builder.add_item(Item(unstrung_bow, "A great longbow, currently unstrung. Nobody can string it", can_take=False))
    # Curator
    builder.add_item(Item(hip_flask, "A hip flask with a strong-smelling liquid inside", can_take=False))
    # Gardener
    builder.add_item(Item(potted_plant, "A small potted plant. The air feels a little fresher, just being near it", can_take=False))
    # Governess
    builder.add_item(Item(needle_and_thread, "Some needle and thread, perfect for sewing up small holes in garments", can_take=False))
    builder.add_item(Item(monogrammed_handkerchief, "Nobody's supposed to have this"))
    # Groundskeeper
    builder.add_item(Item(tobacco_pouch, "A pouch filled with pipe tobacco", can_take=False))
    
    # Entrance Hall
    builder.add_item(Item(decorative_vase, "A delicate porcelain vase with an intricate glaze design"))
    # Cloakroom
    builder.add_item(Item(jaunty_hat, "A hat in the height of fashion. You're lucky nobody's claimed it"))
    builder.add_item(Item(overcoat, "A heavy overcoat to keep off the rain. Why isn't this in the Overcoatroom?"))
    # Drawing Room
    builder.add_item(Item(horse_painting, "An impressionist painting of a horse in mid-gallop", can_take=False))
    builder.add_item(Item(shot_glass, "A whiskey shot glass"))
    # Parlor
    builder.add_item(Item(grand_piano, "An eye-catching mahogany grand piano. It shows signs of use, but it's perfectly in tune", can_take=False,
                          cant_pick_it_up_lines=["It's too big", "It's too heavy", "It's huge, what did you expect?", "Do you think you can fit that in your pocket?", "There's already the monkey in your pocket, stealing all your change; how do you expect to fit this?"]))
    builder.add_item(Item(flower_vase, "A simple vase filled with a bouquet of fresh roses"))
    # Ballroom
    builder.add_item(Item(cocktail_glass, "A crystal cocktail glass for martinis or other mixed drinks"))
    # Dining Room
    builder.add_item(Item(silverware, "Shining silverware glittering brightly"))
    # Kitchen
    builder.add_item(Item(carving_knife, "A long, sharp knife, perfect for carving beef roasts"))
    builder.add_item(Item(roast_beef, "A steaming hot roast beef. It smells delectable", can_take=False))
    builder.add_item(Item(dinner_menu, "Tonight's dinner menu, written by the cook"))
    # Pantry
    builder.add_item(Item(no_tea, "With a thorough search, you find no tea", can_take=False))
    builder.add_item(Item(flour, "A bag of all-purpose wheat flour"))
    builder.add_item(Item(sugar, "A bag of granulated sugar"))
    # Servant's Hall
    builder.add_item(Item(mug, "A sturdy mug for beer or perhaps stronger stuff"))
    builder.add_item(Item(pocket_knife, "A small pocket knife that flips open. It's worn, but the blade is sharp"))
    # Cellar
    builder.add_item(Item(watering_can, "A metal watering can"))
    builder.add_item(Item(upholstered_chair, "A fancy upholstered chair, not currently 'in'", can_take=False))
    builder.add_item(Item(lawn_chair, "The weather is apparently a little too nippy for the Baron to be enjoying it", can_take=False))
    builder.add_item(Item(cleaning_rag, "A discarded cleaning rag. It still looks clean"))
    # Root Cellar
    builder.add_item(Item(jar_of_tomatoes, "A sealed mason jar filled with canned tomatoes"))
    # Wine Cellar
    builder.add_item(Item(corkscrew, "A simple but effective corkscrew for uncorking wine bottles"))
    # Servant's Quarters
    builder.add_item(Item(firewood, "A sturdy block of firewood, cut and ready for the stove"))
    # Laundry Room
    builder.add_item(Item(wallet, "Nobody's claimed this wallet"))
    builder.add_item(Item(mop, "A mop that's wedging the door shut"))
    # Powder Room
    builder.add_item(Item(makeup_kit, "A makeup kit with blush, eyeliner, lipstick and application pads"))
    builder.add_item(Item(lacquer, "A bottle of lacquer for sealing and protecting delicate objects"))
    # Guest Bathroom
    builder.add_item(Item(bar_of_soap, "A fragrant bar of soap for washing hands"))
    # Linen Closet
    builder.add_item(Item(towel, "A bath towel"))
    builder.add_item(Item(bedsheet, "A king-size bedsheet"))
    # Solarium
    builder.add_item(Item(smoking_pipe, "A elegant gentleman's smoking pipe. Don't worry, it's not currently smoking"))
    # Conservatory
    builder.add_item(Item(trowel, "A small trowel for digging in the dirt"))
    # Studio
    builder.add_item(Item(chalice, "A fancy crystal chalice collecting dust. Is it from a palace?"))
    # Patio
    builder.add_item(Item(patio_key, "A key to the Patio door"))
    # Gardens
    builder.add_item(Item(step_ladder, "A short step ladder for reaching high places"))
    builder.add_item(Item(bucket_of_water, "A bucket half-full of water"))
    builder.add_item(Item(mushrooms, "Some mushrooms found growing under the hedge. I feel so silly, I've been ignoring them"))
    # Attic
    builder.add_item(Item(statuette, "A small decorative statuette. Nobody filled it with microfilm. Neither is it a lion in the Scottish highlands."))
    builder.add_item(Item(rocking_horse, "An old, dusty child's rocking horse", can_take=False))
    builder.add_item(Item(letters, "A stack of old letters. Correspondence of previous Barons, neglected and forgotten"))
    builder.add_item(Item(portrait, "A hideous portrait of what is--probably--a decrepit old man", can_take=False))
    builder.add_item(Item(old_hat, "A dusty hat in a very dated style. How trite"))
    builder.add_item(Item(revolution, "There are some who argued the Attic should be beneath the manor. Fortunately, the matter was revolved", can_take=False))

    # Characters
    builder.add_character(Character(butler, "An immaculately dressed butler stands at attention. His white shirt is pressed and starched and his coat and slacks are onyx black with no lint or dust to be seen",
                                    items=[], talk_lines=["May I be of service?", "Are you being served?", "Do you require assistance?"]))
    builder.add_items_to_character(butler, [white_gloves, spectacles, guest_bedroom_key])
    builder.add_character(Character(footman, "A simply dressed footman. He seems anxious", items=[], talk_lines=["Beggin' you're pardon...I'm busy at the moment"]))
    builder.add_items_to_character(footman, [matchbook, servants_quarters_key])
    builder.add_character(Character(cook, "A middle aged woman who looks well-fed, with no-nonsense attitude. She's dressed in a simple blouse and skirt with a clean white apron over them",
                                    items=[], talk_lines=["What are you doing in my kitchen?", "Are you looking for work?"]))
    builder.add_items_to_character(cook, [rolling_pin, apron, wine_glass])
    builder.add_character(Character(scullery_maid, "A distracted-looking scullery maid searches the shelves. Her apron is clean, though slightly wrinkled",
                                    items=[builder.get_item(bobby_pin)], talk_lines=["Do you know where the canned tomatoes are?", "What was I doing?"]))
    builder.add_character(Character(valet, "The baron's gentleman. He's well-dressed and ready to answer the Baron's every beck and call",
                                    items=[builder.get_item(pocket_handkerchief)], talk_lines=["Pleased to make your acquaintance"]))
    builder.add_character(Character(housekeeper, "The manor's housekeeper. Her dress is modest, black with a white apron over top.",
                                    items=[], talk_lines=["Sorry, but this isn't the place for you"]))
    builder.add_items_to_character(housekeeper, [ledger, study_key])
    builder.add_character(Character(sommelier, "The Baron's personal sommelier, who ensures the Baron is only served the best wines and spirits",
                                    [builder.get_item(wine_bottle)], ["This is all far too expensive for you"]))
    builder.add_character(Character(house_maid, "A frantic house maid scrubbing fruitlessly at dirt on the window", items=[builder.get_item(root_cellar_key)],
                                    talk_lines=["Why won't this stain come out? Oh, are you talking to me?", "Scrub, scrub, scrub...Sorry, you were saying?"]))
    builder.add_character(Character(baron, "The Baron and owner of the manor and surrounding land. He has an imperious air and seems to be in a foul mood, though you're not certain he has any others...",
                                    items=[], talk_lines=["I'm very busy...", "Who do you think you are?"]))
    builder.add_items_to_character(baron, [solarium_key, unstrung_bow])
    builder.add_character(Character(gardener, "The manor's head gardener. He's dressed in sturdy outdoor gear with an array of tools poking out of his overalls",
                                    items=[builder.get_item(potted_plant)], talk_lines=["These plants won't water themselves", "Where did I..."]))
    builder.add_character(Character(curator, "The Baron's art curator who maintains the manor's collection of art and antiquities that the Baron completely deserves to own",
                                    items=[builder.get_item(hip_flask)], talk_lines=["Are you here to see the Baron's collection?", "Do you like what you see?"]))
    builder.add_character(Character(governess, "The governess for the Baron's children. Her dress is quite fancy and she clearly works hard on her image",
                                    items=[], talk_lines=["How did you get in here?", "I haven't seen you before...", "Do you he'll notice..."]))
    builder.add_items_to_character(governess, [monogrammed_handkerchief, needle_and_thread])
    builder.add_character(Character(groundskeeper, "The groundskeeper of the estate. Everything outside the manor house is his domain. He takes his job very seriously",
                                    items=[builder.get_item(tobacco_pouch)], talk_lines=["This place is a lot of work, but you have to admire it"]))

    # Rooms
    builder.add_room(Room(entrance_hall, "A grand entrance hall with marble staircases leading up to the balcony overlooking the Great Hall",
                          character=builder.get_character(butler), items=[builder.get_item(decorative_vase)], neighbors=[]))
    builder.add_room(Room(cloakroom, "A modest cloakroom to store visitors coats and hats", items=[], neighbors=[builder.get_room(entrance_hall)]))
    builder.add_items_to_room(cloakroom, [jaunty_hat, overcoat])
    builder.add_room(Room(drawing_room, "An elegant drawing room with stately chairs and a fine couch. The walls are covered in beautiful paintings",
                          items=[], neighbors=[builder.get_room(entrance_hall)]))
    builder.add_items_to_room(drawing_room, [horse_painting, shot_glass])
    builder.add_room(Room(parlor, "The stately parlor for entertaining guests. In addition to several chairs, it has a grand piano and a handful of bookcases. The books don't look like they've been touched",
                          character=builder.get_character(footman), items=[], neighbors=[builder.get_room(entrance_hall)]))
    builder.add_items_to_room(parlor, [grand_piano, flower_vase])
    builder.add_room(Room(great_hall, "The large main hall of manor. Several doors branch off from the room. There's a balcony that runs around the perimeter of the first floor",
                          items=[], neighbors=[builder.get_room(entrance_hall)]))
    builder.add_room(Room(ballroom, "The grand ballroom of the manor. It has a large dance floor in the middle of the room, with small tables scattered around the edges for cocktails and conversation. There's a small orchestra pit to one side for the musicians",
                          items=[builder.get_item(cocktail_glass)], neighbors=[builder.get_room(great_hall), builder.get_room(parlor)]))
    builder.add_room(Room(study, "The Baron's private study. It's well-furnished and a comfortable place to relax with close friends or to work quietly and...undisturbed",
                          character=builder.get_character(baron), items=[], neighbors=[]))
    builder.connect_rooms(study, great_hall, Door(builder.get_room(study), builder.get_room(great_hall), is_locked=True, key=builder.get_item(study_key)))
    builder.connect_rooms(study, ballroom, Door(builder.get_room(study), builder.get_room(ballroom), is_locked=True, key=builder.get_item(study_key)))
    builder.add_room(Room(dining_room, "The dining room with a grand banquet table in the center of the room. The table is set with plates and silverware and candelabras. The floors are hardwood and serving stations are set up at the side near the kitchen",
                          items=[builder.get_item(silverware)], neighbors=[builder.get_room(great_hall), builder.get_room(drawing_room)]))
    builder.add_room(Room(kitchen, "The kitchen of the manor. Everything is polished to a bright shine. Everything is well-used, but well maintained",
                          character=builder.get_character(cook), items=[], neighbors=[builder.get_room(dining_room)]))
    builder.add_items_to_room(kitchen, [carving_knife, roast_beef, dinner_menu])
    builder.add_room(Room(pantry, "The manor's well-stocked pantry. It is filled with a variety of canned goods and other nonperishables",
                          character=builder.get_character(scullery_maid), items=[], neighbors=[builder.get_room(kitchen)]))
    builder.add_items_to_room(pantry, [no_tea, flour, sugar])
    builder.add_room(Room(servants_hall, "The modest servant's hall of the manor. It's not flashy, but it is clean and well-kept",
                          character=builder.get_character(valet), items=[], neighbors=[builder.get_room(kitchen)]))
    builder.add_items_to_room(servants_hall, [mug, pocket_knife])
    builder.add_room(Room(servants_quarters, "The living and sleeping quarters for the live-in staff. The wood stove in the center keeps it homey and warm. Though there is a fair amount of dust and wood ash",
                            character=builder.get_character(housekeeper), items=[builder.get_item(firewood)], neighbors=[]))
    builder.connect_rooms(servants_quarters, servants_hall,
                          Door(builder.get_room(servants_quarters), builder.get_room(servants_hall), is_locked=True, key=builder.get_item(servants_quarters_key)))
    builder.add_room(Room(laundry_room, "A large laundry room for washing the manor's laundry. It has relics of the past alongside more modern washing equipment", items=[], neighbors=[]))
    builder.add_items_to_room(laundry_room, [mop, wallet])
    builder.connect_rooms(laundry_room, servants_hall,
                          Door(builder.get_room(laundry_room), builder.get_room(servants_hall), is_locked=True, key=builder.get_item(mop),
                               unlock_str="The mop is no longer blocking the door", locked_str="Something is blocking the door"))
    builder.add_room(Room(cellar, "The manor's large cellar, used as a storage area for seasonal furniture and other odds and ends",
                          items=[], neighbors=[builder.get_room(servants_hall)]))
    builder.add_items_to_room(cellar,[watering_can, upholstered_chair, lawn_chair, cleaning_rag])
    builder.add_room(Room(root_cellar, "The root cellar for storing root vegetables and other food items in a stable environment",
                          items=[builder.get_item(jar_of_tomatoes)], neighbors=[]))
    builder.connect_rooms(root_cellar, cellar, Door(builder.get_room(root_cellar), builder.get_room(cellar), is_locked=True, key=builder.get_item(root_cellar_key)))
    builder.add_room(Room(wine_cellar, "The manor's well-stocked wine cellar. It's filled with kegs of beer along with bottles and casks of various wines. I think there's a cask of Amontillado somewhere around here",
                          character=builder.get_character(sommelier), items=[builder.get_item(corkscrew)], neighbors=[builder.get_room(cellar)]))
    builder.add_room(Room(balcony, "The first floor balcony that rings the Great Hall. There are several bedrooms and other rooms accessible from here",
                          items=[], neighbors=[builder.get_room(entrance_hall)]))
    builder.add_room(Room(powder_room, "The ladies' powder room. It colorfully decorated and contains all the luxuries a lady might need in privacy",
                          items=[], neighbors=[builder.get_room(balcony)]))
    builder.add_items_to_room(powder_room, [makeup_kit, lacquer])
    builder.add_room(Room(guest_bathroom, "A public bathroom for use by the guests", items=[builder.get_item(bar_of_soap)], neighbors=[builder.get_room(balcony)]))
    builder.add_room(Room(guest_bedroom, "One of several guest bedrooms in the manor. It is furnished simply, but everything is well-made", items=[], neighbors=[]))
    builder.connect_rooms(guest_bedroom, balcony, Door(builder.get_room(guest_bedroom), builder.get_room(balcony), is_locked=True, key=builder.get_item(guest_bedroom_key)))
    builder.add_room(Room(walk_in_closet, "A spacious walk-in closet. It has a laundry chute in the corner, though the handle seems to be broken. You might be able to open it with something thin and sturdy",
                          items=[], neighbors=[builder.get_room(guest_bedroom)]))
    builder.connect_rooms(walk_in_closet, laundry_room, Door(builder.get_room(walk_in_closet), builder.get_room(laundry_room), is_one_way=True, is_locked=True,
                                                             key=builder.get_item(bobby_pin), unlock_str="You push the bobby pin through the hole and the door opens",
                                                             locked_str="You need something small and thin to release the lock mechanism"))
    builder.add_room(Room(linen_closet, "A sizable linen closet for storing bed linens and bath towels", items=[], neighbors=[builder.get_room(balcony)]))
    builder.add_items_to_room(linen_closet, [towel, bedsheet])
    builder.add_room(Room(observatory, "The manor's observatory with a telescope and large window for viewing the night sky. The window is dirty",
                          character=builder.get_character(house_maid), items=[], neighbors=[builder.get_room(balcony)]))
    builder.add_room(Room(back_hall, "The main hall at the rear of the manor. Not as ostentatious as the Entrance Hall, but it's no slouch either", items=[], neighbors=[]))
    builder.connect_all_rooms(back_hall, [great_hall, servants_hall, balcony])
    builder.add_room(Room(conservatory, "The manor's conservatory, filled with potted plants for the Baron's enjoyment in the colder months",
                          character=builder.get_character(gardener), items=[builder.get_item(trowel)], neighbors=[builder.get_room(back_hall)]))
    builder.add_room(Room(gallery, "A decadent art gallery showing off some of the Baron's finest paintings and statues",
                          character=builder.get_character(curator), items=[], neighbors=[builder.get_room(back_hall)]))
    builder.add_room(Room(studio, "A modest art studio, currently used mostly for storage, but clearly it was used by prior denizens of the manor",
                          items=[builder.get_item(chalice)], neighbors=[]))
    builder.connect_all_rooms(studio, [back_hall, gallery])
    builder.add_room(Room(solarium, "The manor's private space for the Baron and his family, it is well-furnished and comfortable, though you feel uncomfortable encroaching here. There's a trap door in the ceiling, out of easy reach",
                          character=builder.get_character(governess), items=[builder.get_item(smoking_pipe)], neighbors=[]))
    builder.connect_rooms(solarium, balcony, Door(builder.get_room(solarium), builder.get_room(balcony), is_locked=True, key=builder.get_item(solarium_key)))
    builder.add_room(Room(attic, "The manor's attic. It is cluttered with odds and ends accumulated from many generations passing through the manor's halls", items=[], neighbors=[]))
    builder.add_items_to_room(attic, [portrait, letters, statuette, rocking_horse, old_hat, revolution])
    builder.connect_rooms(attic, solarium, Door(builder.get_room(attic), builder.get_room(solarium), is_locked=True, key=builder.get_item(step_ladder),
                                                unlock_str="You used the Step Ladder to reach the door", locked_str="You need something to reach the door"))
    builder.add_room(Room(master_bedroom, "The master bedroom, where the Baron sleeps. A breeze blows in from the window overlooking the gardens. The furnishings are sumptuous and they seem to be asking 'What are you doing here?'",
                          items=[], neighbors=[builder.get_room(solarium)]))
    builder.add_room(Room(patio, "The back patio of the manor. It has some tables and chairs for guests to enjoy the outdoors, while still sheltered from the elements",
                          items=[builder.get_item(patio_key)], neighbors=[]))
    builder.connect_rooms(patio, back_hall, Door(builder.get_room(patio), builder.get_room(back_hall), is_locked=True, key=builder.get_item(patio_key)))
    builder.connect_rooms(patio, conservatory, Door(builder.get_room(patio), builder.get_room(conservatory), is_locked=True, key=builder.get_item(patio_key)))
    builder.add_room(Room(gardens, "The sprawling gardens of the estate, overlooked from the patio. The gardens are verdant and well-maintained by the gardeners and groundskeeper",
                          character=builder.get_character(groundskeeper), items=[], neighbors=[builder.get_room(patio)]))
    builder.add_items_to_room(gardens, [step_ladder, bucket_of_water, mushrooms])
    builder.connect_rooms(master_bedroom, gardens, Door(builder.get_room(master_bedroom), builder.get_room(gardens), is_one_way=True, is_locked=True, key=builder.get_item(bedsheet),
                                                        unlock_str="You twist the bedsheet into a rope, tie it to the bedpost and throw the end out the open window",
                                                        locked_str="It's a long way down to the Gardens. You'll need something to climb down"))

    # Goals
    builder.add_character_goal(butler, HaveItemsGoal(builder.get_character(butler), 
                        ("If you insist, I could really use a cloth to clean my spectacles", [builder.get_item(pocket_handkerchief)]),
                        ("you may visit the guest bedroom", give_item, (builder.get_character(butler), player, builder.get_item(guest_bedroom_key)))))
    builder.add_character_goal(footman, HaveItemsGoal(builder.get_character(footman),
                        ("these people get on my nerves. I need something to take the edge off", [builder.get_item(hip_flask)]),
                        ("I guess I don't need this key", give_item, (builder.get_character(footman), player, builder.get_item(servants_quarters_key)))))
    builder.add_character_goal(footman, HaveItemsGoal(builder.get_character(footman),
                        ("I can't think...I just...I really need something to calm my nerves", [builder.get_item(mushrooms)]),
                        ("I suppose I don't need these matches...", give_item, (builder.get_character(footman), player, builder.get_item(matchbook)))))
    builder.add_character_goal(cook, HaveItemsGoal(builder.get_character(cook),
                  ("I wish people would stop leaving glasses all around the house", builder.get_items([mug, cocktail_glass, shot_glass, chalice])),
                  ("you can have this clean glass, though I'll probably have to fetch it again myself...", give_item, (builder.get_character(cook), player, builder.get_item(wine_glass)))))
    builder.add_character_goal(scullery_maid, HaveItemsGoal(builder.get_character(scullery_maid),
                            ("I'm looking for some canned tomatoes", [builder.get_item(jar_of_tomatoes)]),
                            ("you can have this extra bobby pin", give_item, (builder.get_character(scullery_maid), player, builder.get_item(bobby_pin)))))
    builder.add_character_goal(valet, HaveItemsGoal(builder.get_character(valet),
                    ("I need to fix a few items of the Baron's but I can't find my kit", [builder.get_item(needle_and_thread)]),
                    ("I don't need this handkerchief right now", give_item, (builder.get_character(valet), player, builder.get_item(pocket_handkerchief)))))
    builder.add_character_goal(house_maid, HaveItemsGoal(builder.get_character(house_maid), 
                            ("I really need soap and water to get this dirt out", builder.get_items([bar_of_soap, bucket_of_water, cleaning_rag])),
                            ("oh, I don't even know why I have this key", give_item, (builder.get_character(house_maid), player, builder.get_item(root_cellar_key)))))
    builder.add_character_goal(baron, HaveItemsGoal(builder.get_character(baron),
                    ("if you insist on invading my personal space, I could really use a drink", builder.get_items([wine_bottle, corkscrew, wine_glass])),
                    ("you may visit the Solarium. I think I left my pipe up there", give_item, (builder.get_character(baron), player, builder.get_item(solarium_key)))))
    builder.add_character_goal(baron, HaveItemsGoal(builder.get_character(baron),
                    ("I seem to have misplaced my pipe", builder.get_items([matchbook, tobacco_pouch, smoking_pipe])),
                    ("you can have this old bow passed down through my family. It's broken and I don't want it anymore", give_item, (builder.get_character(baron), player, builder.get_item(unstrung_bow)))))
    builder.add_character_goal(housekeeper, HaveItemsGoal(builder.get_character(housekeeper),
                            ("this room could really use something for all the dust. The maids don't have much incentive to clean in here", [builder.get_item(potted_plant)]),
                            ("the Baron doesn't like to be disturbed, but he hates not being attended to more...", give_item, (builder.get_character(housekeeper), player, builder.get_item(study_key)))))
    builder.add_character_goal(sommelier, HaveItemsGoal(builder.get_character(sommelier),
                        ("I'm supposed to be preparing the wine menu for tonight, but I've forgotten what the cook is serving", [builder.get_item(dinner_menu)]),
                        ("I guess you can have this...just don't open any of the bottles in here; you couldn't afford them", give_item, (builder.get_character(sommelier), player, builder.get_item(wine_bottle)))))
    builder.add_character_goal(gardener, HaveItemsGoal(builder.get_character(gardener),
                        ("I'm supposed to be watering the plants, but I misplaced my watering can", [builder.get_item(watering_can)]),
                        ("you can have this potted plant. It's good at clearing dust from the air", give_item, (builder.get_character(gardener), player, builder.get_item(potted_plant)))))
    builder.add_character_goal(curator, HaveItemsGoal(builder.get_character(curator),
                        ("I need something to help protect this damaged sketch by the late Baroness", [builder.get_item(lacquer)]),
                        ("you can have my flask. I keep trying to quit", give_item, (builder.get_character(curator), player, builder.get_item(hip_flask)))))
    builder.add_character_goal(governess, HaveItemsGoal(builder.get_character(governess),
                        ("I really want to look my best", [builder.get_item(makeup_kit)]),
                        ("I think the valet dropped his sewing kit", give_item, (builder.get_character(governess), player, builder.get_item(needle_and_thread)))))
    builder.add_character_goal(groundskeeper, HaveItemsGoal(builder.get_character(groundskeeper),
                            ("I can't find my pocket knife", [builder.get_item(pocket_knife)]),
                            ("I'll share my tobacco with you. Though the Baron's always taking my stash", give_item, (builder.get_character(groundskeeper), player, builder.get_item(tobacco_pouch)))))

    manor = builder.build_level(entrance_hall)
    manor.AddPlayerGoal(HaveItemsGoal(player,
                    ("I misplaced several of my possessions somewhere in the manor. I hope nobody ran off with them",
                     builder.get_items([wallet, jaunty_hat, monogrammed_handkerchief, statuette, unstrung_bow])),
                    ("I'll have everything I need", win, (player, f"Congratulations {player.GetName()}! You found all your stuff. Nobody took it"))))
    return manor


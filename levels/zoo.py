from characters.character import Character
from characters.goal import HaveItemsGoal
from characters.goal import MissingItemsGoal
from functions.goals import add_item
from functions.goals import give_item
from functions.goals import give_items
from functions.goals import give_updated_item
from functions.goals import transform_item
from functions.goals import transform_items
from functions.goals import update_door
from functions.goals import unlock_door
from functions.goals import remove_character
from functions.goals import replace_goal
from items.item import Container
from items.item import Item
from rooms.room import Door
from rooms.room import Room
from rooms.building import Building

from characters.player import Player, win, lose

def build_zoo(player: Player) -> Building:
    # Ticket Vendor
    entrance_ticket = Item("Entrance Ticket", "A ticket required for entry into the park", can_take=False)

    # Human
    tubman = Item("Tubman", "A $20 bill; using its official 'cool' name, of course", can_take=False)

    # Health Food Vendor
    wool_candy = Item("Wool Candy", "Delicious candied alpaca wool", can_take=False)
    hopcorn = Item("Hopcorn", "Corns from wallaby feet, heated in salt and oil. Delectable", can_take=False)
    oyster_sauce = Item("Oyster Sauce", "A bottle of oyster sauce.", can_take=False)

    # Gift Shop Clerk
    bubble_gum = Item("Bubble Gum", "A pat of bubble gum, still in its wrapper", can_take=False)
    awesome_gift = Item("Awesome Gift", "A...totally awesome gift. The ultimate reward for collecting all the stamps. You are completely blown away by its awe-inspiring wondrousness", can_take=False)

    # Meerkats
    loose_paper = Item("Loose Paper", "A loose piece of paper sticking off the meerkats, blowing in the wind")
    map_part1 = Item("Map Part", "Upon examination, this appears to be half a map written on the back of a napkin, but to where?")
    treasure_map = Item("Treasure Map", "A bonafide treasure map. It looks like it points to some place in the Prairie Exhibit")

    # Hippo Calf
    yoyo = Item("Yo-yo", "A yo-yo on a string. The original fidget spinner", can_take=False)

    # Mumble
    spiffy_shoes = Item("Spiffy Shoes", "A pair of shiny dancing shoes", can_take=False)
    sauna_key = Item("Sauna Key", "A key to open the Sauna", can_take=False)

    # Bob
    green_tea = Item("Green Tea", "A mug of steaming green tea", can_take=False)

    # Sea Otters
    stones = Item("Stones", "A collection of rounded stones", can_take=False)
    oysters = Item("Oysters", "A bunch of oysters, collected by the sea otters", can_take=False)

    # Coyote
    genius_card = Item("Genius Card", "A certified genius card", can_take=False)
    rocket_skates = Item("Rocket Skates", "A pair of rocket-powered roller skates", can_take=False)

    # Road Runner
    bird_seed = Item("Bird Seed", "A pile of bird seed", can_take=False)

    # Jack Camel
    sunglasses = Item("Sunglasses", "A pair of 'cool' sunglasses", can_take=False)
    pixie_stick = Item("Pixie Stick", "A small plastic tube filled with pulverized pixies (or so I surmise)", can_take=False)

    # Bison
    fleece = Item("Fleece", "Presumably made from Bison wool, but you don't want to commit a faux pas by asking", can_take=False)

    # Hummingbird
    nectar = Item("Ambrosia", "Nectar of the gods! (Which gods, do you suppose?)", can_take=False)

    # Piranha
    phone_charger = Item("Phone Charger", "A universal phone charger. It will charge any* phone", can_take=False)
    cherry_bomb = Item("Cherry Bomb", "A small cherry-sized bomb. A bit on the nose, if you ask me", can_take=False)

    # Great White Shark
    salt = Item("Salt", "Some salt. So did, um, you see that coming?", can_take=False)

    # Hermit Crab
    waterproof_matches = Item("Waterproof Matches", "A box of waterproof matches, able to light even underwater!", can_take=False)
    bowie_knife = Item("Bowie Knife", "A small bowie knife", can_take=False)
    hatchet = Item("Hatchet", "A very small axe", can_take=False)

    # Aquarium Zookeeper
    lye = Item("Lye", "Caustic lye, used for cleaning and purifying", can_take=False)
    ammonia = Item("Ammonia", "A cleaning agent", can_take=False)

    # Snake
    dart = Item("Dart", "A dart for throwing at a dart board", can_take=False)
    lockpicks = Item("Lockpicks", "A set of lockpicks", can_take=False)

    # Inky
    odd_apple = Item("Apple", "Smelling this apple, you get a strong whiff of...horseradish?", can_take=False)

    # The Toad
    ruby = Item("Ruby", "This 'ruby' has a few cracks and chips in it. Totally not colored glass.", can_take=False)
    master_cable = Item("Master Cable", "I'm not sure what it's for, but The Toad is really attached to it", can_take=False)

    # Food Court Cafeteria Worker
    refillable_cup = Item("Cup", "A refillable drink cup for use in the Food Court", can_take=False)
    bison_burger = Item("Bison Burger", "It seems in poor taste, regardless whether it's truthful about its contents, though it certainly smells good", can_take=False)
    ostrich_nuggets = Item("Ostrich Nuggets", "It might just be a marketing ploy. A baffling one", can_take=False)

    # Sunny
    teething_ring = Item("Teething Ring", "A baby's teething ring that has seen a surprising amount of use", can_take=False)

    # Drinks Machine
    coffee_cup = Item("Cup", "A cup of coff--Upon closer inspection, the liquid is almost, but not quite, entirely unlike coffee")

    # Food Court Cook
    cinnamon = Item("Cinnamon", "A glass spice jar, filled with cinnamon", can_take=False)

    # Raffle Machine
    ten_grand = Item("10 Grand", "A grand reward for the 1 millionth visitor", can_take=False)
    lion_plushie = Item("Lion Plushie", "A large, fluffy lion plushie. A kingly prize", can_take=False)
    moustache = Item("Moustache", "A fake, stick-on moustache", can_take=False)
    googly_eyes = Item("Googly Eyes", "A pair of glasses with googly eyes instead of lenses", can_take=False)

    # Carpenter
    oyster_knife = Item("Oyster Knife", "A dull-bladed knife for opening oysters", can_take=False)

    # Money
    abe = Item("Abe", "A $5 bill. Honestly, you should know that")
    vip_pass = Item("VIP Pass", "A VIP pass. The holder of this pass can get free refreshments from zoo vendors") # secret

    # Parking Lot
    discarded_plastic_cup = Item("Plastic Cup", "A discarded plastic cup that someone dropped on the ground instead of throwing away. There's still a little residue in the bottom")

    # Rubbish Bins
    burger_wrapper = Item("Burger Wrapper", "A food wrapper smeared with ketchup, mustard and wilted pieces of lettuce")
    flattened_water_bottle = Item("Broken Water Bottle", "A flattened plastic water bottle. It looks like it was stepped on several times")
    cockroaches = Item("Cockroaches", "A bunch of cockroaches roaming around the rubbish bins", can_take=False, cant_pick_it_up_lines=["What did you expect? When you get close, they scatter", "Seems like you'll need to lure them into a trap or something"])
    expired_ticket = Item("Paper Scrap", "On inspection, it's someone's ticket from a previous day.")
    candy_wrapper = Item("Candy Wrapper", "A candy wrapper sticky with chocolate and caramel")
    something_unmentionable = Item("Something Unmentionable", "I can't even--")
    cup_with_cockroaches = Item("Plastic Cup", "A plastic cup with a few cockroaches crawling around in the bottom") # transformed from discarded plastic cup

    # Main Promenade
    daisies = Item("Daisies", "Some daisies found growing along the main promenade path. I'm sure the zoo won't miss a couple")
    peonies = Item("Peonies", "A bed of brightly colored peonies", can_take=False)
    tulips = Item("Tulips", "A chatty bunch of bright red flowers", can_take=False)

    # Gift Shop
    gift_shop_stamp_card = Container("Stamp Card", "A promotional stamp card. Collect all the stamps and get a free gift!* (There's more written here, but it's too small to read)")

    # Stamps
    africa_stamp = Item("Lion Stamp", "A stamp of a lion", can_take=False)
    polar_stamp = Item("Walrus Stamp", "A stamp of a walrus", can_take=False)
    desert_stamp = Item("Scorpion Stamp", "A stamp of a scorpion", can_take=False)
    prairie_stamp = Item("Bison Stamp", "A stamp of a bison", can_take=False)
    aviary_stamp = Item("Falcon Stamp", "A stamp of a falcon", can_take=False)
    aquarium_stamp = Item("Starfish Stamp", "A stamp of a starfish", can_take=False)
    herpetarium_stamp = Item("Tree Frog Stamp", "A stamp of a tree frog", can_take=False)

    # Tokens
    africa_token = Item("Lion Token", "A token with an image of a lion on it", can_take=False)
    polar_token = Item("Walrus Token", "A token with an image of a walrus on it")
    desert_token = Item("Scorpion Token", "A token with an image of a scorpion")
    prairie_token = Item("Bison Token", "A token with an image of a bison")
    aviary_token = Item("Falcon Token", "A token with an image of a falcon")
    aquarium_token = Item("Starfish Token", "A token with an image of a starfish")
    herpetarium_token = Item("Tree Frog Token", "A token with an image of a tree frog", can_take=False)

    dirty_token = Item("Dirty Token", "A dirt-encrusted token. No amount of scrubbing manages to clean the dirt off so you can't tell what it's for")

    # Elephant Enclosure
    peanut_shells = Item("Peanut Shells", "A scattered pile of peanut shells. Hope you aren't allergic")

    # Meerkat Cage
    main_cable = Item("Cable", "A high voltage power cable")

    # Seal Enclosure
    hammer = Item("Hammer", "A hammer. What more do you want to know?")
    crutches = Item("Crutches", "A pair of crutches for a rather diminuitive figure")

    # Sauna
    snow = Item("Snow", "Piles of snow", can_take=False, cant_pick_it_up_lines=["If you pick that up, it will melt and make everything wet", "There's too much to remove by hand"])

    # North America Room
    bird_feather = Item("Bird Feather", "A feather dropped from a bird, possibly a crow or raven")

    # Aerie
    bottle_cap = Item("Bottle Cap", "A shiny metal bottle cap")

    # Lair
    fabrege_egg = Item("Faberge egg", "A Fabergé egg. It's stunning and clearly doesn't belong here", can_take=False)
    ming_vase = Item("Ming Vase", "A beautiful vase from the Ming Dynasty", can_take=False)
    david_statue = Item("Statue of David", "Somehow, it seems to be the Statue of David", can_take=False, cant_pick_it_up_lines=["You're no Incredible Hulk"])
    mona_lisa = Item("Mona Lisa", "How did the Mona Lisa get here? The curator of the Louvre is most certainly not smiling", can_take=False)

    # Amazon Room
    one_way_ticket = Item("Old Ticket", "An expired ticket")

    # South American Room
    dart_board = Item("Dart Board", "A standard-issue dart board, with a bunch of fly decals stuck to it", can_take=False, cant_pick_it_up_lines=["It's firmly affixed to the wall"])

    # East Promenade
    truffles = Item("Truffles", "Some truffles found growing under the trees. Seems you have a good sniffer")

    # Food Court
    spectacles = Item("Spectacles", "A large pair of spectacles. They seem to big for a human")
    napkin = Item("Napkin", "At first, it looks like a slightly used napkin, but maybe it's actually some kind of drawing?")
    map_part2 = Item("Map Part", "Looking at the drawing, it seems to be half of a map. But to where? And where's the other half?")

    # Food Court Seating Area
    food_tray = Item("Food Tray", "A plastic tray for carrying food around the food court")
    hamster_plushie = Item("Hamster Plushie", "It looks like a child may have misplaced their toy since hamsters aren't typically featured animals at the zoo")

    # Food Court Refill Station
    spiked_coffee_cup = Item("Cup", "A cup filled with 'enhanced' drink that is almost, but not quite, entirely unlike coffee", can_take=False)

    # Food Court Kitchen
    vinegar = Item("Vinegar", "Bottle half-full of white vinegar")
    lox = Item("Lox", "It's odd to find smoked salmon in a pressurized cont--oh, this is Liquid Oxygen. That makes more sense, though less sense why you found it in a kitchen.")
    black_pepper = Item("Black Pepper", "A pepper grinder filled with black peppercorns", can_take=False)
    tomato_can = Item("Tomato Can", "An empty tomato can")

    # Utility Room
    step_ladder = Item("Step Ladder", "A step ladder. Useful for getting a step up")


    # Characters

    ticket_vendor = Character("Ticket Vendor", "In charge of selling tickets and admitting entrance to the zoo", items=[entrance_ticket], talk_lines=["Get yer tickets here...", "$20 for a ticket"])
    human = Character("Human", "This is totally a human being. Not five meerkats standing on each other's shoulders in an overcoat. Defintely not that.",
                    items=[tubman], talk_lines=["We--I am a totally real human. Just like you.", "We aren't breakin--I am just enjoying the weather among these loud, smelly hrududus..."])
    health_food_vendor = Character("Health Food Vendor", "Vendor with a stall selling 'healthy' things to eat. Absolutely no cotton candy or popcorn. Not a one.",
                                items=[wool_candy, hopcorn, oyster_sauce], talk_lines=["Get health food here!", "Only healthy food for discerning patrons!", "Optimistic prices!"])
    gift_shop_clerk = Character("Gift Shop Clerk", "The clerk behind the register. Despite all the bustle around her, she seems incredibly bored.", items=[bubble_gum],
                                talk_lines=["Come on...buy stuff...or don't", "I can't believe I left my charger at home..."])
    gift_shop_clerk.AddWontTake(gift_shop_stamp_card)

    # Stamp Machines
    africa_exhibit_stamp_machine = Character("Stamp Machine", "A stamp machine for the Gift Shop promo. Give it a token, get a stamp",
                                            items=[], talk_lines=["Insert one token, insert your card, get my stamp"])
    africa_exhibit_stamp_machine.AddWontTake(gift_shop_stamp_card)
    polar_exhibit_stamp_machine = Character("Stamp Machine", "A stamp machine for the Gift Shop promo. Give it a token, get a stamp",
                                            items=[], talk_lines=["Insert one token, insert your card, get my stamp"])
    polar_exhibit_stamp_machine.AddWontTake(gift_shop_stamp_card)
    desert_exhibit_stamp_machine = Character("Stamp Machine", "A stamp machine for the Gift Shop promo. Give it a token, get a stamp",
                                            items=[], talk_lines=["Insert one token, insert your card, get my stamp"])
    desert_exhibit_stamp_machine.AddWontTake(gift_shop_stamp_card)
    prairie_exhibit_stamp_machine = Character("Stamp Machine", "A stamp machine for the Gift Shop promo. Give it a token, get a stamp",
                                            items=[], talk_lines=["Insert one token, insert your card, get my stamp"])
    prairie_exhibit_stamp_machine.AddWontTake(gift_shop_stamp_card)
    aviary_stamp_machine = Character("Stamp Machine", "A stamp machine for the Gift Shop promo. Give it a token, get a stamp",
                                            items=[], talk_lines=["Insert one token, insert your card, get my stamp"])
    aviary_stamp_machine.AddWontTake(gift_shop_stamp_card)
    aquarium_stamp_machine = Character("Stamp Machine", "A stamp machine for the Gift Shop promo. Give it a token, get a stamp",
                                            items=[], talk_lines=["Insert one token, insert your card, get my stamp"])
    aquarium_stamp_machine.AddWontTake(gift_shop_stamp_card)
    herpetarium_stamp_machine = Character("Stamp Machine", "A stamp machine for the Gift Shop promo. Give it a token, get a stamp",
                                            items=[], talk_lines=["Insert one token, insert your card, get my stamp"])
    herpetarium_stamp_machine.AddWontTake(gift_shop_stamp_card)


    # Bad
    piranha = Character("Piranha", "A small fish from the Amazon with incredibly sharp teeth and a bad attitude", items=[phone_charger, cherry_bomb],
                        talk_lines=["Nobody told me this would be a one-way ticket!"])
    snake = Character("Snake", "A python of moderate size. He sizes you up, but you're a little big for his taste. He's having a bad day, all around",
                    items=[dart, lockpicks], talk_lines=["I can crack any lock! So of course they put me in an enclosure without **any** locksssss!"])
    wolf = Character("Wolf", "A timberwolf with a silvery coat. He gives you a sly look. I have a bad feeling about this one", items=[],
                    talk_lines=["One day, I'm going to be known as the greatest wolf in heistory"])
    great_white_shark = Character("Shark", "A great white shark swimming around a tiny enclosure. It looks like, if he had hair, he'd be having a bad hair day. You're not sure how you can tell...",
                                items=[], talk_lines=["You only think I'm a Great White because that's the role they want me to play..."])
    tarantula = Character("Tarantula", "A large tarantula spider. She seems to be dancing badly to a frantic tune; her legs constantly tripping over each other", items=[],
                        talk_lines=["I can totally hack it...", "The jokes on them anyway, my venom's not even deadly"])


    meerkats = Character("Meerkats", "These are the meerkats living in the meerkat enclosure. It's not a bunch of hastily painted papier-mâché made from napkins. That would be absurd.",
                        items=[loose_paper], talk_lines=[])
    dumbo = Character("Jumbo Jr", "This elephant with exceedingly large, floppy ears stands close to the walkway, staring forlornly at the sky and twitching his trunk in agitation", items=[],
                    talk_lines=["You haven't seen the pink elephants anywhere, have you?", "Why do the birds get all the fun?"])
    hippo_calf = Character("Hippo Calf", "A young hippopatamus staring at passers-by outside his enclosure", items=[yoyo], talk_lines=["Why s'it always so cold?", "What are you look'n at?"])
    giraffe = Character("Giraffe", "A long-necked giraffe contentedly munching on some leaves from a nearby tree", items=[], talk_lines=["Who's down there?", "What a bother, I've lost my spectacles..."])
    lion_king = Character("Lion King", "The Lion King's golden mane clashes oddly with his dark brown bristly fur. He also has a surprising number of...tusks...for a lion",
                        items=[africa_token], talk_lines=["Hakuna--Uh, bow before me, supplicant!", "I am the king of the animals! <Snort>, erm, <roar>"])

    mumble = Character("Mumble", "A dejected looking penguin with braces on both legs. He sits glumly on the edge of his enclosure", items=[spiffy_shoes],
                    talk_lines=["Do I LOOK happy to you?", "I should never have gone on that journey. It was just a ring..."])
    bob = Character("Polar Bear", "A large polar bear wearing sunglasses reclines in his enclosure", items=[sunglasses, green_tea],
                    talk_lines=["Honestly, I prefer tea...", "It's so awkward being right next to the penguins. We're not even from the same hemisphere! What do we have to talk about?"])
    sea_otters = Character("Sea Otters", "A raft of sea otters lying on their backs in the water bashing oysters with rocks", items=[stones, oysters], talk_lines=["We can do it!"])

    wile_e_coyote = Character("Coyote", "A coyote is nosing through a wooden crate labelled 'ACME'", items=[genius_card, rocket_skates], talk_lines=["I'm a super genius!", "Oh, I can taste it now..."])
    road_runner = Character("Road Runner", "A road runner peeking out from behind a saguaro cactus", items=[], talk_lines=["Meep meep", "Meep"])
    jack_camel = Character("Camel", "A cool-looking camel wearing a pair of sunglasses. He's got something between his lips...it's a pixie stick", items=[sunglasses, pixie_stick],
                        talk_lines=["Lung cancer's no joke", "The surgeon general's my best friend"])

    bison = Character("Bison", 'An American bison, not a "Buffalo"', items=[fleece], talk_lines=["I'm a proud Bison"])
    prairie_dogs = Character("Prairie Dogs", "A colony of prairie dogs, aggressively eyeing you", items=[], talk_lines=["This place is going to the Dogs, am I right?", "We run this town"])

    something_shiny = Item("Something Shiny", "You can't get a good look at it clasped in the Raven's talon, but it does gleam", can_take=False)
    raven = Character("Raven", "A raven roosts on a bust of the goddess Athena overlooking the entryway. He's clutching something shiny in his talon", items=[something_shiny], talk_lines=["Nevermore", "Lenore?"])
    hummingbird = Character("Hummingbird", "A small hovering bird with an insatiable appetite, flapping its wings almost 100 times a second", items=[],
                            talk_lines=["Sweet, sweet, sweet. Everyone's hooked on sweets here"])
    norwegian_blue = Character("Parrot", "A remarkable blue parrot with beautiful plumage, though he seems a bit stiff", items=[bird_seed], talk_lines=["Thor, god of thunder, strike you!", "Got any cuttle fish?", "Oh my precious fjords..."])

    hermit_crab = Character("Hermit Crab", "A hermit crab, hanging out in the coastal seas. He has a collection of tools and other odds and ends",
                            items=[waterproof_matches, bowie_knife, hatchet], talk_lines=["So many people always encroaching on my space", "Don't they know what I am?"])
    aquarium_zookeeper = Character("Zookeeper", "A zookeeper fiddling with cleaning solvents at a table in the Pump Room", items=[lye, ammonia],
                                talk_lines=["How did you get in here?", "Is this the right mix?"])

    incredibly_deadly_viper = Character("Inky", "This is the incredibly deadly viper and he's utterly terrifying. You should run the other way. Immediately", items=[odd_apple],
                                        talk_lines=["Calm down. This is all a simple misunderstanding...", "<sigh> I really hate pranks", "I could use something to bite"])
    the_toad = Character("The Toad", "A puffed up and pompous cane toad. We are not amused", items=[ruby, master_cable],
                        talk_lines=["My master plan will soon come to fruition...", "One day, the King will remember me...", "I know you'll find this diverting"])
    dart_frog_elder = Character("Dart Frog Elder", "A poison dart frog elder residing in the Dart Club. He looks distinguished, though he's clearly startled by your unexpected arrival",
                                items=[herpetarium_token], talk_lines=["This is a membership-only establishment. For being clever enough to find it, I'm willing to grant you an honorary membership if you can answer this question: what is the perfect color?"])
    dart_frog_elder.SetSecretWord("Green")
    dart_frog_elder.SetSecretAction(give_item, (dart_frog_elder, player, herpetarium_token))

    cafeteria_worker = Character("Cafeteria Worker", "A bland cafeteria worker. I'm sure the food has more flavor", items=[refillable_cup, bison_burger, ostrich_nuggets],
                                talk_lines=["Lunch, get yer lunch here!", "I'm not salty!"])
    sunny = Character("Sunny", "A toddler with a sunny disposition to go along with her name. She has an impressive set of incisors, which she enjoys showing off. Her siblings seem to be preoccupied",
                    items=[teething_ring], talk_lines=["Looking for...good...bites"])
    drinks_machine = Character("Drinks Machine", "The drinks machine at the Refilling Station stamped with a corporate logo, SCC. However, it seems to be broken; only the hot coffee nozzle seems to be working",
                            items=[], talk_lines=["Share and Enjoy!"])
    cook = Character("Cook", "A busy cook frantically preparing food for the food court patrons. She seems too distracted to pay you much attention", items=[cinnamon],
                    talk_lines=["You don't belong back here", "I'm terribly, terribly busy"])

    raffle_machine = Character("Raffle Machine", "A machine offering a chance for a prize based on your ticket number", items=[ten_grand, lion_plushie, googly_eyes, moustache],
                            talk_lines=["Insert your ticket, win a prize", "You could be our 1 millionth visitor!"])

    carpenter = Character("Carpenter", "A carpenter with a variety of woodworking tools on his belt. He seems to be on break, at the moment", items=[oyster_knife],
                        talk_lines=["Where'd that Walrus run off to?", "Hang on, the sea is not boiling hot...Why did he--?"])
    technician = Character("Technician", "An electrician and technician working on wiring up the new turnstiles. She seems annoyed", items=[],
                        talk_lines=["How did you get in here?", "That power outage last night broke the firmw--Hey, who are you?"])

    # Unfortunate
    coach_genghis = Character("Athletic Coach", "A school athletics coach hanging around the Africa Exhibit. He looks distinctive...", items=[],
                            talk_lines=["You haven't seen three students of mine, have you? They were supposed to be running laps..."])
    detective_dupin = Character("Detective", "A 'cool' looking police detective stalking up and down the promenade. It's the strangest thing...", items=[],
                                talk_lines=["Be cool and tell me if you've seen three suspects running through here recently?"])
    shirley = Character("Receptionist", "A receptionist taking a day off to visit the zoo. She's quite tall and imposing. I could've sworn...", items=[],
                        talk_lines=["I accidently spilled coffee on three workers' time cards and I need to find them to fix my mistake. You haven't seen them, have you?"])
    mattathias = Character("Doctor", "The chief medical officer of a hospital, spending a day at the zoo. But isn't that--?", items=[],
                        talk_lines=["Three patients have gone missing. I need to find them.", "A patient is in desperate need of a cranioectomy and I can't find them"])
    gunther = Character("Auctioneer", "A auctioneer visiting the Aviary. He wears a pair of sunglasses and a tailored suit. Have you--?", items=[],
                        talk_lines=["Cananyonelocatethreeveryvaluableitemscurrentlylooseinthiszoo?"])
    captain_sham = Character("Sea Captain", "A ship captain visiting the Aquarium. He has a peg leg, in this day and age. You get a sense of déjà vu", items=[],
                            talk_lines=["Avast! Have ye seen three young fishies around these parts?"])
    stephano = Character("Herpetologist", "A member of a herpetological society. He seems vaguely familiar", items=[], talk_lines=["Have you seen three...lizards running around here?"])



    # Rooms

    zoo_entrance = Room("Zoo Entrance", "The entrance to the zoo. There's a gigantic sign emblazoned with the zoo's name: Creature Comforts Zoo. So many places to go. So many things to see. None of them being moral quandaries, of course",
                        character=ticket_vendor, items=[], neighbors=[])
    parking_lot = Room("Parking Lot", "The parking lot outside the zoo. It's almost full. Fortunately you take mass transit meaning you didn't need to cicle endlessly searching for a spot...Um, why are you here?",
                    character=human, items=[discarded_plastic_cup], neighbors=[zoo_entrance])
    rubbish_bins = Room("Rubbish Area", "The zoo's rubbish bins located next to the parking lot, though separated enough that the stench doesn't reach. Far. There are some cockroaches crawling around under the bins",
                        items=[burger_wrapper, flattened_water_bottle, cockroaches, expired_ticket, candy_wrapper, something_unmentionable], neighbors=[parking_lot])
    main_promenade = Room("Main Promenade", "The main promenade providing access to each section of the park. It's packed with people moving about in all directions. You can see the entrances to all the other areas of the park here, along with the food court and the gift shop. The gift shop has some special promotion in the display window",
                        character=health_food_vendor, items=[daisies, peonies, tulips], neighbors=[])
    main_promenade.AddNeighbor(zoo_entrance, Door(main_promenade, zoo_entrance, is_locked=True, key=entrance_ticket,
                                                unlock_str="The turnstile rotates, allowing you to pass through", locked_str="The turnstile won't turn unless you have a ticket"))
    gift_shop = Room("Gift Shop", "'Get yer kitsch. Get yer kitsch here.' Every amusement park needs one of these. It's packed to the gills with people and garish stuffed toys and other animal paraphernalia. The featured display has some kind of stamp card",
                    character=gift_shop_clerk, items=[gift_shop_stamp_card], neighbors=[main_promenade])

    africa_exhibit_entrance = Room("Africa Entrance", "The African Exhibit where all the stereotypically African animals reside. (In reality, most hail from Georgia)",
                                character=africa_exhibit_stamp_machine, items=[dirty_token], neighbors=[main_promenade])
    africa_promenade = Room("Africa Promenade", "The promenade for the Africa Exhibit. Weight limit: 6 tonnes", character=coach_genghis, items=[], neighbors=[africa_exhibit_entrance])
    meerkat_enclosure = Room("Meerkat Exhibit", "The enclosure where the meerkats are currently residing. You can see some kind of rope hanging over the back fence of the cage, but the enclosure wall is out of reach",
                            character=meerkats, items=[], neighbors=[africa_promenade])
    meerkat_cage = Room("Meerkat Cage", "The inside of the meerkat cage. Now you're trapped and you'll never get out. Oh wait, meerkats can't climb a three foot wall. I guess you're okay",
                        character=meerkats, items=[main_cable], neighbors=[])
    elephant_enclosure = Room("Elephant Exhibit", "The enclosure for the majestic African elephants. Don't jump in all at once", character=dumbo, items=[peanut_shells], neighbors=[africa_promenade, meerkat_enclosure])
    hippopotamus_enclosure = Room("Hippopotamus Exhibit", "An exhibit half-submerged in water for the hippopotamuses to frolic in. Or to, you know, stand around in",
                                character=hippo_calf, items=[], neighbors=[africa_promenade])
    giraffe_enclosure = Room("Giraffe Exhibit", "The place where the giraffes are hemmed in. Clearance: 20 ft", character=giraffe, items=[], neighbors=[africa_promenade, hippopotamus_enclosure])
    lions_den = Room("Lion's Den", "A currently closed exhibit for the king of the animals. Despite being closed, it seems the king is in attendance...", character=lion_king, items=[],
                    neighbors=[])

    polar_exhibit_entrance = Room("Polar Entrance", "The Polar Exhibit, showcasing the animals from colder climes. So cool!", character=polar_exhibit_stamp_machine,
                                items=[], neighbors=[main_promenade])
    polar_promenade = Room("Polar Promenade", "The promenade for the Polar Exhibit. It's quite divisive", character=detective_dupin, items=[], neighbors=[polar_exhibit_entrance])
    penguin_enclosure = Room("Penguin Exhibit", "The enclosure for the penguins. I think I see Morgan Freeman fighting David Attenborough in the bushes...", character=mumble, items=[], neighbors=[polar_promenade])
    polar_bear_enclosure = Room("Polar Bear Exhibit", "The enclosure for the polar bears. They're a magnetic bunch", character=bob, items=[], neighbors=[polar_promenade, penguin_enclosure])
    seal_enclosure = Room("Seal Exhibit", "The place to be a seal. It's got my approval", character=None, items=[hammer, crutches], neighbors=[polar_promenade])
    sea_otter_enclosure = Room("Sea Otter Exhibit", "A place for the sea otters to frolic and play", character=sea_otters, items=[], neighbors=[polar_promenade, seal_enclosure])
    sauna = Room("Sauna", "A sauna, perfect for enduring the cold polar days. The hot stones are missing and it's currently filled with snow", character=None, items=[snow], neighbors=[])

    desert_exhibit_entrance = Room("Desert Entrance", "The Desert Exhibit, for animals used to running across hot sand day in, day out.", character=desert_exhibit_stamp_machine,
                                items=[], neighbors=[main_promenade])
    desert_promenade = Room("Desert Promenade", "The promenade for the Desert Exhibit. It's oddly...devoid...of people. Almost, um, what's the word?", character=shirley,
                            items=[], neighbors=[desert_exhibit_entrance])
    desert_insect_room = Room("Desert Insects", "Exhibit for desert insects. This place is small time", character=tarantula, items=[], neighbors=[desert_promenade])
    desert_reptile_room = Room("Desert Reptiles", "Exhibit for desert reptiles. Gila monsters and rattlesnakes galore. Tsssssssh!", items=[], neighbors=[desert_promenade, desert_insect_room])
    sonoran_desert_room = Room("Sonoran Desert Exhibit", "The entirety of the Sonoran Desert crammed into one enclosure. There are a surprising number of ACME crates lying around...",
                            character=wile_e_coyote, items=[], neighbors=[desert_promenade])
    saharan_desert_room = Room("Saharan Desert Exhibit", "The harsh Saharan Desert biome, full of...camels. One hump or two?", character=jack_camel, items=[], neighbors=[desert_promenade, sonoran_desert_room])
    sonoran_desert_cage = Room("Sonoran Desert Cage", "The interior of the Sonoran Desert Exhibit. There's a coyote-shaped hole in the wall connecting to the public exhibit area. Amid the rubble, you can see a lot of shiny rocks, but you can't find anything of note on your own",
                            character=road_runner, items=[], neighbors=[])

    prairie_exhibit_entrance = Room("Prairie Entrance", "The Prairie Exhibit, where the buffalo buffalo buffalo about roaming charges and the dear deer play with the singular antelopes",
                                    character=prairie_exhibit_stamp_machine, items=[], neighbors=[main_promenade])
    prairie_promenade = Room("Prairie Promenade", "The promenade for the Prairie Exhibit. Someone's built a little house here...", character=mattathias,
                            items=[], neighbors=[prairie_exhibit_entrance])
    prairie_predators = Room("Prairie Predators", "The area designated for the prairie predators. Not within 5 miles of a school", character=wolf, items=[], neighbors=[prairie_promenade])
    prairie_bison = Room("Bison Exhibit", "The enclosure for the bison in all their majestic glory. Don't sell them short, lad", character=bison, items=[], neighbors=[prairie_promenade, prairie_predators])
    prairie_burrowers = Room("Prairie Burrowers", "The enclosure for the burrowers of the prairie. Get ready to dig in", character=prairie_dogs, items=[], neighbors=[prairie_promenade])
    prairie_grazers = Room("Prairie Grazers", "A place for prairie herbivores to hang. Salad beware...", character=None, items=[], neighbors=[prairie_promenade, prairie_burrowers])
    lair = Room("Lair", "Someone's constructed an elaborate lair underneath the Prairie Exhibit. There are all kinds of priceless artifacts here, stolen from different parts of the city. Does anything catch your eye?",
                character=prairie_dogs, items=[prairie_token, fabrege_egg, ming_vase, david_statue, mona_lisa], neighbors=[])

    aviary_entrance = Room("Aviary Entrance", "Entrance to the Aviary, home to birds of all varieties. I'm all atwitter!", character=aviary_stamp_machine,
                        items=[], neighbors=[main_promenade])
    aviary_promenade = Room("Aviary Promenade", "The promenade for the Aviary. You must realize by now, I'm just winging it", character=gunther,
                            items=[], neighbors=[aviary_entrance])
    north_america_room = Room("North American Birds", "The enclosure for the birds of North America. They seem to be birdcalling it in here...", character=raven, items=[bird_feather],
                            neighbors=[aviary_promenade])
    tropical_rainforest_room = Room("Tropical Birds", "An enclosure filled with tropical birds and plants. There's a painting of a goat on one end the room and a crab on the other",
                                    character=norwegian_blue, items=[], neighbors=[aviary_promenade, north_america_room])
    hummingbird_room = Room("Hummingbird Room", "An enclosure with bringing you up close and personal with hummingbirds. Watch out for the tone deaf ones", character=hummingbird,
                            items=[], neighbors=[aviary_promenade])
    grasslands_room = Room("Grassland Birds", "You'll quiver and quake at the birds here...quails. It's quails and pheasants. How nice!", items=[], neighbors=[aviary_promenade, hummingbird_room])
    aerie = Room("Aerie", "An eagle's aerie perched at the peak of the Aviary. It's only accessible with the aid of a flying friend", character=dumbo, items=[bottle_cap], neighbors=[])

    aquarium_entrance = Room("Aquarium Entrance", "The entrance to the Aquarium. Seems fishy...", character=aquarium_stamp_machine, items=[], neighbors=[main_promenade])
    aquarium_promenade = Room("Aquarium Promenade", "The promenade for all the rooms of the aquarium. Finally", character=captain_sham, items=[], neighbors=[aquarium_entrance])
    freshwater_room = Room("Freshwater Fish", "The freshwater biome, where the fish and other underwater denizens enjoy a low-sodium diet", character=None, items=[], neighbors=[aquarium_promenade])
    amazon_room = Room("Amazon Fish", "The Amazonian biome, where denizens of the Amazon live. While supplies last", character=piranha, items=[one_way_ticket], neighbors=[aquarium_promenade, freshwater_room])
    coastal_room = Room("Coastal Fish", "The coastal biome. A place for ocean denizens that stick to the shallow end", character=hermit_crab, items=[], neighbors=[aquarium_promenade])
    ocean_room = Room("Ocean Fish", "The ocean biome. A place for all the critters of the deep. It's all so profound.", character=great_white_shark, items=[],
                    neighbors=[aquarium_promenade, coastal_room])
    pump_room = Room("Pump Room", "Turns out fish need a lot of water to survive and it has to be cleaned regularly. So they need a big machine to circulate the clean water in and dirty water out and customers generally don't want to see that, so they keep all that here underneath the Aquarium",
                    character=aquarium_zookeeper, items=[], neighbors=[])

    herpetarium_entrance = Room("Herpetarium Entrance", "The entrance to the Herpetarium, where the reptiles and amphibians live. The scale of this place!", character=herpetarium_stamp_machine,
                                items=[], neighbors=[main_promenade])
    herpetarium_promenade = Room("Herpetarium Promenade", "The promenade for the Herpetarium. Slither on through", character=stephano, items=[], neighbors=[herpetarium_entrance])
    reptile_room = Room("Reptile Room", "Oddly unspecific, it's home to all manner of our scaly friends, even the most terrifying of them all, the Incredibly Deadly Viper",
                        character=incredibly_deadly_viper, items=[], neighbors=[herpetarium_promenade])
    amphibian_room = Room("Amphibian Room", "Not to be outdone, the amphibians had to have their own room too", character=the_toad, items=[], neighbors=[herpetarium_promenade, reptile_room])
    africa_room = Room("African Reptiles", "Room for African reptiles. Clearly they're too good to reside with their brethren in the Africa Exhibit", character=snake,
                    items=[], neighbors=[herpetarium_promenade])
    south_america_room = Room("South American Reptiles", "Room featuring South American reptiles and amphibians. Tree frogs and boa constrictors. They even have a dart board",
                            character=None, items=[dart_board], neighbors=[herpetarium_promenade, africa_room])
    the_dart_club = Room("The Dart Club", "A club for Dart Frogs, cleverly hidden behind a dart board. The room is decked out with green palm fronds and green lily pads. The assorted dart frogs sit around sipping green beverages with green umbrellas in them",
                        character=dart_frog_elder, items=[], neighbors=[])

    food_court = Room("Food Court", "Of course, the other captive audience needs food too. At completely reasonable prices. There are public restrooms here, a seating area and a kitchen where the food is prepared",
                    character=cafeteria_worker, items=[spectacles, napkin], neighbors=[main_promenade])
    food_court_seating_area = Room("Seating Area", "The seating area for the food court. There are various groups and families sitting here eating or waiting for food. Three unattended children stand out: a teenage girl with her hair tied up with a ribbon while fiddling with something on the table, a glasses-clad boy with his nose in a dusty tome, and a toddler. She flashes an impressive toothy grin when you look at her",
                        character=sunny, items=[food_tray, hamster_plushie], neighbors=[food_court, main_promenade])
    food_court_refill_station = Room("Refill Station", "A drinks station for refilling drinks, so long as you have a cup.", character=drinks_machine, items=[], neighbors=[food_court, food_court_seating_area])
    food_court_kitchen = Room("Kitchen", "A hectic food court kitchen. There's only one cook working back here, slinging burgers (literally) and other food items at the serving counter", character=cook,
                            items=[vinegar, lox, black_pepper, tomato_can], neighbors=[food_court])

    east_promenade = Room("East Promenade", "The promenade along the eastern edge of the park. You can reach several of the exhibits from here", character=raffle_machine, items=[truffles],
                        neighbors=[polar_promenade, aquarium_promenade, desert_promenade])
    west_promenade = Room("West Promenade", "The promenade along the western edge of the park. You can reach several of the exhibits from here", items=[abe],
                        neighbors=[aviary_promenade, africa_promenade, herpetarium_promenade])

    construction_site_entrance = Room("Construction Site Entrance", "Part of the zoo is currently cordoned off and undergoing renovations. The fencing seems hastily erected and there is a gap between a couple of sections",
                            character=carpenter, items=[], neighbors=[prairie_promenade])
    construction_site = Room("Construction Site", "The construction site at the zoo. It seems they're building a second entrance to let even more people into the park. The new turnstiles have been built and a technician is working on them.",
                            character=technician, items=[], neighbors=[])
    construction_site.AddNeighbor(construction_site_entrance, Door(construction_site, construction_site_entrance, is_locked=True,
                                                                unlock_str="You slip through the gap in the fencing", locked_str="The Carpenter glares at you"))
    utility_room = Room("Utility Room", "The utility room built to provide power to the new zoo entrance. There are damaged wires and tiny footprints everywhere. The main trunk cable is missing and a display interface on the wall is dark",
                        character=None, items=[step_ladder], neighbors=[construction_site])
    renovated_entrance = Room("Renovated Entrance", "The new zoo entrance currently under construction. It looks identical to the main entrance, other than the various pieces of construction equipment strewn about",
                            character=None, items=[vip_pass], neighbors=[])
    renovated_entrance.AddNeighbor(construction_site, Door(renovated_entrance, construction_site, is_locked=True, unlock_str="The turnstile rotates, allowing you to pass through",
                                                        locked_str="The turnstile lacks power"))


    # Goals

    ticket_vendor.AddGoal(HaveItemsGoal(ticket_vendor, ("$20 for a ticket. No entry without a ticket", [tubman]),
                                        ("you may enter", give_item, (ticket_vendor, player, entrance_ticket))))
    human.AddGoal(HaveItemsGoal(human, ("we're--Ah, I, am hungry. I--could use a snack. A human snack of course. Not tasty cockroaches. No not that.", [cup_with_cockroaches]),
                                ("you can have this very real ticket to the pris--zoo, the zoo, yes", give_item, (human, player, tubman))))

    # Stamp machines
    africa_exhibit_stamp_machine.AddGoal(HaveItemsGoal(africa_exhibit_stamp_machine, ("insert a token", [africa_token]),
                                                    ("you can insert your stamp card", africa_exhibit_stamp_machine.RemoveWontTake, (gift_shop_stamp_card,))))
    africa_exhibit_stamp_machine.AddGoal(HaveItemsGoal(africa_exhibit_stamp_machine, ("insert your stamp card", [gift_shop_stamp_card]),
                                                    ("get a stamp", add_item, (africa_exhibit_stamp_machine, africa_stamp, gift_shop_stamp_card, player))))
    polar_exhibit_stamp_machine.AddGoal(HaveItemsGoal(polar_exhibit_stamp_machine, ("insert a token", [polar_token]),
                                                    ("you can insert your stamp card", polar_exhibit_stamp_machine.RemoveWontTake, (gift_shop_stamp_card,))))
    polar_exhibit_stamp_machine.AddGoal(HaveItemsGoal(polar_exhibit_stamp_machine, ("insert your stamp card", [gift_shop_stamp_card]),
                                                    ("get a stamp", add_item, (polar_exhibit_stamp_machine, polar_stamp, gift_shop_stamp_card, player))))
    desert_exhibit_stamp_machine.AddGoal(HaveItemsGoal(desert_exhibit_stamp_machine, ("insert a token", [desert_token]),
                                                    ("you can insert your stamp card", desert_exhibit_stamp_machine.RemoveWontTake, (gift_shop_stamp_card,))))
    desert_exhibit_stamp_machine.AddGoal(HaveItemsGoal(desert_exhibit_stamp_machine, ("insert your stamp card", [gift_shop_stamp_card]),
                                                    ("get a stamp", add_item, (desert_exhibit_stamp_machine, desert_stamp, gift_shop_stamp_card, player))))
    prairie_exhibit_stamp_machine.AddGoal(HaveItemsGoal(prairie_exhibit_stamp_machine, ("insert a token", [prairie_token]),
                                                    ("you can insert your stamp card", prairie_exhibit_stamp_machine.RemoveWontTake, (gift_shop_stamp_card,))))
    prairie_exhibit_stamp_machine.AddGoal(HaveItemsGoal(prairie_exhibit_stamp_machine, ("insert your stamp card", [gift_shop_stamp_card]),
                                                    ("get a stamp", add_item, (prairie_exhibit_stamp_machine, prairie_stamp, gift_shop_stamp_card, player))))
    aviary_stamp_machine.AddGoal(HaveItemsGoal(aviary_stamp_machine, ("insert a token", [aviary_token]),
                                                    ("you can insert your stamp card", aviary_stamp_machine.RemoveWontTake, (gift_shop_stamp_card,))))
    aviary_stamp_machine.AddGoal(HaveItemsGoal(aviary_stamp_machine, ("insert your stamp card", [gift_shop_stamp_card]),
                                                    ("get a stamp", add_item, (aviary_stamp_machine, aviary_stamp, gift_shop_stamp_card, player))))
    aquarium_stamp_machine.AddGoal(HaveItemsGoal(aquarium_stamp_machine, ("insert a token", [aquarium_token]),
                                                    ("you can insert your stamp card", aquarium_stamp_machine.RemoveWontTake, (gift_shop_stamp_card,))))
    aquarium_stamp_machine.AddGoal(HaveItemsGoal(aquarium_stamp_machine, ("insert your stamp card", [gift_shop_stamp_card]),
                                                    ("get a stamp", add_item, (aquarium_stamp_machine, aquarium_stamp, gift_shop_stamp_card, player))))
    herpetarium_stamp_machine.AddGoal(HaveItemsGoal(herpetarium_stamp_machine, ("insert a token", [herpetarium_token]),
                                                    ("you can insert your stamp card", herpetarium_stamp_machine.RemoveWontTake, (gift_shop_stamp_card,))))
    herpetarium_stamp_machine.AddGoal(HaveItemsGoal(herpetarium_stamp_machine, ("insert your stamp card", [gift_shop_stamp_card]),
                                                    ("get a stamp", add_item, (herpetarium_stamp_machine, herpetarium_stamp, gift_shop_stamp_card, player))))

    # Stamp Quests
    giraffe.AddGoal(HaveItemsGoal(giraffe, ("I can't find my spectacles anywhere", [spectacles]),
                                ("Having a long neck with 20/20 vision has certain advantages...", africa_promenade.AddNeighbor, (lions_den, Door(africa_promenade, lions_den)))))
    lion_king.AddGoal(HaveItemsGoal(lion_king, ("I demand you bring me a dish fit for a <snort> king!", [truffles]),
                                    ("I will bestow upon you my precious medallion", give_item, (lion_king, player, africa_token))))
    mumble.AddGoal(HaveItemsGoal(mumble, ("I want to relax in the sauna, but I can't find my crutches", [crutches]),
                                ("I'll give you the key so you can unlock it and make sure it's working", give_item, (mumble, player, sauna_key))))
    carpenter.AddGoal(HaveItemsGoal(carpenter, ("I seem to have misplaced my hammer", [hammer]),
                                    ("after what happened with that walrus...I won't need this knife anymore", give_item, (carpenter, player, oyster_knife))))
    sea_otters.AddGoal(HaveItemsGoal(sea_otters, ("we can't opens these strange clams", [oyster_knife]),
                                    ("we won't need all these stones anymore", give_item, (sea_otters, player, stones))))

    wile_e_coyote.AddGoal(HaveItemsGoal(wile_e_coyote, ("my rocket skates arrived without fuel", [lox]),
                                        ("you'll see my genius in action", sonoran_desert_cage.AddNeighbor, (sonoran_desert_room, Door(sonoran_desert_cage, sonoran_desert_room)))))
    norwegian_blue.AddGoal(HaveItemsGoal(norwegian_blue, ("my perch could use some sprucing up and I think some daisies would do nicely", [daisies]),
                                        ("you can have some of my chow", give_item, (norwegian_blue, player, bird_seed))))

    prairie_dogs.AddGoal(HaveItemsGoal(prairie_dogs, ("we've been digging tunnels looking for treasure, but we haven't managed to find anything yet", [treasure_map]),
                                    ("we'd be willing to share any filthy lucre we manage to uncover", prairie_predators.AddNeighbor, (lair, Door(prairie_predators, lair)))))
    dumbo.AddGoal(HaveItemsGoal(dumbo, ("I wish I could fly...", [bird_feather]),
                                ("I could show you the sights", elephant_enclosure.AddNeighbor, (aerie, Door(elephant_enclosure, aerie)))))

    hermit_crab.AddGoal(HaveItemsGoal(hermit_crab, ("My shell's getting a wee bit tight of late. I could really use a new home", [tomato_can]),
                                    ("I might be willing to part with some of my survival gear", give_item, (hermit_crab, player, waterproof_matches))))
    piranha.AddGoal(HaveItemsGoal(piranha, ("I'm breaking out of this joint. I won this cherry bomb from the raffle machine, but I need something to light it", [waterproof_matches]),
                                ("I'll break out my friends and you'll see it all on the news tonight!", pump_room.AddNeighbor, (amazon_room, Door(pump_room, amazon_room)))))
    aquarium_zookeeper.AddGoal(HaveItemsGoal(aquarium_zookeeper, ("I'm trying to test the cleaning solution I'm using, but I need somthing really dirty to test it on", [dirty_token]),
                                            ("I'll know the solution will clean the water properly", give_updated_item, (aquarium_zookeeper, player, dirty_token, aquarium_token,
                                                                                                                        'The Zookeeper drops the token into the beaker in front of her and swirls the contents around. Before your eyes, the dirt dissolves from the token and returns it to a bright shine. The Zookeeper pulls the token out with a pair of tongs, "Perfect, thank you so much. Here, you can have it back"'))))

    snake.AddGoal(HaveItemsGoal(snake, ("they may feed me in here, but I've always got room for more and they never get me my favorite, hamster", [hamster_plushie]),
                                ("I might be willing to trade this implement I found. It's pointy, but not strong enough to break me out of here", give_item, (snake, player, dart))))

    gift_shop_clerk.AddGoal(HaveItemsGoal(gift_shop_clerk, ("<sigh> give me a completed stamp card", [gift_shop_stamp_card]),
                                        ("you will get a...totally awesome prize", give_item, (gift_shop_clerk, player, awesome_gift))))


    # Trading Game
    raffle_machine.AddGoal(HaveItemsGoal(raffle_machine, ("your ticket could be a winner", [entrance_ticket]),
                                        ("win a prize", give_item, (raffle_machine, player, moustache))))
    great_white_shark.AddGoal(HaveItemsGoal(great_white_shark, ("I could always use a better disguise...", [moustache]),
                                            ("I have a secret ingredient, just for you", give_item, (great_white_shark, player, salt))))
    cook.AddGoal(HaveItemsGoal(cook, ("I need the perfect ingredient to really make my food pop", [salt]),
                            ("you can have this cinnamon, it's highly overrated anyway", give_item, (cook, player, cinnamon))))
    sunny.AddGoal(HaveItemsGoal(sunny, ("good bites need...cinnamon", [cinnamon]),
                                ("my friend Inky likes biting", give_item, (sunny, player, teething_ring))))
    incredibly_deadly_viper.AddGoal(HaveItemsGoal(incredibly_deadly_viper, ("I enjoy biting things!", [teething_ring]),
                                                ("you can have my apple", give_item, (incredibly_deadly_viper, player, odd_apple))))
    piranha.AddGoal(HaveItemsGoal(piranha, ("I really need something spicy for this sashimi, but with a hint of sweetness", [odd_apple]),
                                ("I found this thing that fell off a truck...", give_item, (piranha, player, phone_charger))))
    gift_shop_clerk.AddGoal(HaveItemsGoal(gift_shop_clerk, ("I really need to charge my phone", [phone_charger]),
                                        ("I have some spare gum", give_item, (gift_shop_clerk, player, bubble_gum))))
    bison.AddGoal(HaveItemsGoal(bison, ("I want something I can really chew", [bubble_gum]),
                                ("I have some fleece I could spare", give_item, (bison, player, fleece))))
    hippo_calf.AddGoal(HaveItemsGoal(hippo_calf, ("I could really use something t'keep me warm", [fleece]),
                                                ("you could have this yo-yo. I'm not sure why I have it since I don't even have fingers", give_item, (hippo_calf, player, yoyo))))
    bob.AddGoal(HaveItemsGoal(bob, ("I'm just so bored. I wish I had something to distract me", [yoyo]),
                            ("I'll share my tea with you", give_item, (bob, player, green_tea))))
    hummingbird.AddGoal(HaveItemsGoal(hummingbird, ("I'm tired of all the sugar. I want a non-sweet pick-me-up", [green_tea]),
                                    ("I could give you some of this purported nectar of the gods (it's overrated)", give_item, (hummingbird, player, nectar))))
    jack_camel.AddGoal(HaveItemsGoal(jack_camel, ("I hate to admit it, but I'm parched. Do you have something sweet to drink? You may have noticed I have a bit of a sweet tooth", [nectar]),
                                    ("I have an extra pixie stick, if you like", give_item, (jack_camel, player, pixie_stick))))
    health_food_vendor.AddGoal(HaveItemsGoal(health_food_vendor, ("I'm looking for the perfect ingredient to give my food that razzmatazz. It's got to be fantastical", [pixie_stick]),
                                            ("I'm not sure why they put this in my cart", give_item, (health_food_vendor, player, oyster_sauce))))

    hammy = Item("Hammy", "A $10 bill", can_take=False)
    health_food_vendor.AddGoal(HaveItemsGoal(health_food_vendor, ("$10 for wool candy", [hammy]),
                                            ("enjoy the sweetest wool you ever tasted", give_item, (health_food_vendor, player, wool_candy))))
    health_food_vendor.AddGoal(HaveItemsGoal(health_food_vendor, ("$10 for a bag of hopcorn", [hammy]),
                                            ("you get the best corns you ever had", give_item, (health_food_vendor, player, hopcorn))))
    cafeteria_worker.AddGoal(HaveItemsGoal(cafeteria_worker, ("$15 for a tasty bison burger", [abe, hammy]),
                                        ("you get the tastiest burger in the park", give_item, (cafeteria_worker, player, bison_burger))))
    cafeteria_worker.AddGoal(HaveItemsGoal(cafeteria_worker, ("$15 for some delicious ostrich nuggets", [abe, hammy]),
                                        ("you get the best nuggets in the park", give_item, (cafeteria_worker, player, ostrich_nuggets))))
    cafeteria_worker.AddGoal(HaveItemsGoal(cafeteria_worker, ("$5 for a drink. Free refills!", [abe]),
                                        ("you get a refillable cup", give_item, (cafeteria_worker, player, refillable_cup))))
    regular_drinks_machine_goal = HaveItemsGoal(drinks_machine, ("insert cup to fill", [refillable_cup]),
                                        ("Share and Enjoy!", give_updated_item, (drinks_machine, player, refillable_cup, coffee_cup, "A hot, dark liquid sprays out of the nozzle into the cup")))
    spiked_drinks_machine_goal = HaveItemsGoal(drinks_machine, ("insert cup to fill", [refillable_cup]),
                                        ("Share and Enjoy!", give_updated_item, (drinks_machine, player, refillable_cup, spiked_coffee_cup, "A hot, dark liquid sprays out of the nozzle into the cup")))
    drinks_machine.AddGoal(regular_drinks_machine_goal)
    drinks_machine.AddGoal(HaveItemsGoal(drinks_machine, ("I am programmed to provide the perfect drink for your needs, but some parts are currently missing. I need a source of umami", [oyster_sauce]),
                                        ("I will make the perfect drink just for you. Share and Enjoy!", replace_goal,
                                        (drinks_machine, regular_drinks_machine_goal, spiked_drinks_machine_goal, 'The machine sucks the bottle of oyster sauce inside it and begins to whir and beep. Lights flash, then it stops and says, "I have calculated the perfect drink for you. Share and enjoy!"'))))

    carpenter.AddGoal(HaveItemsGoal(carpenter, ("I could use some coffee", [coffee_cup]),
                                    ("I'd be happier", give_updated_item, (carpenter, player, coffee_cup, refillable_cup, 'In one long slurp, the Carpenter drinks the contents of the cup and hands the cup back. "Thanks! Got any more?"'))))


    health_food_vendor.AddGoal(HaveItemsGoal(health_food_vendor, ("get free food with a VIP Pass", [vip_pass]),
                                            ("Get the VIP treatment", give_items, (health_food_vendor, player, [wool_candy, hopcorn, vip_pass]))))
    cafeteria_worker.AddGoal(HaveItemsGoal(cafeteria_worker, ("free food with a VIP Pass", [vip_pass]),
                                        ("Get the VIP treatment", give_items, (cafeteria_worker, player, [bison_burger, ostrich_nuggets, vip_pass]))))


    # Unpossible
    fulfillment = Item("Fulfillment", "Something The Toad will never have", can_take=False)
    contentment = Item("Contentment", "Something else The Toad will never find", can_take=False)
    the_toad.AddGoal(HaveItemsGoal(the_toad, ("I will have what's rightfully mine", [fulfillment, contentment]),
                                ("you will be rewarded beyond your wildest dreams", win, (the_toad, "You flushed it all away..."))))

    baudelaire_fortune = Item("Baudelaire Fortune", "The fortune of the Baudelaire family", can_take=False)
    coach_genghis.AddGoal(HaveItemsGoal(detective_dupin, ("I need to find three delinquent students", [baudelaire_fortune]),
                                        ("I will have everything I worked so hard for", win, (shirley, "It is a truly unfortunate event..."))))
    detective_dupin.AddGoal(HaveItemsGoal(shirley, ("I need to find three dangerous murder suspects", [baudelaire_fortune]),
                                        ("I will have everything I worked so hard for", win, (mattathias, "It is a truly unfortunate event..."))))
    shirley.AddGoal(HaveItemsGoal(mattathias, ("I really need to find those workers", [baudelaire_fortune]),
                                ("I will have everything I worked so hard for", win, (gunther, "It is a truly unfortunate event..."))))
    mattathias.AddGoal(HaveItemsGoal(gunther, ("I need to find those patients", [baudelaire_fortune]),
                                    ("I will have everything I worked so hard for", win, (captain_sham, "It is a truly unfortunate event..."))))
    gunther.AddGoal(HaveItemsGoal(captain_sham, ("Ineedtofindthoseitems", [baudelaire_fortune]),
                                ("I will have everything I worked so hard for", win, (stephano, "It is a truly unfortunate event..."))))
    captain_sham.AddGoal(HaveItemsGoal(stephano, ("I need to find those fishies", [baudelaire_fortune]),
                                    ("I will have everything I worked so hard for", win, (coach_genghis, "It is a truly unfortunate event..."))))
    stephano.AddGoal(HaveItemsGoal(coach_genghis, ("I need to find those reptiles", [baudelaire_fortune]),
                                ("I will have everything I worked so hard for", win, (detective_dupin, "It is a truly unfortunate event..."))))


    # Room Triggers

    rubbish_bins.AddGoal(HaveItemsGoal(rubbish_bins, ("", [discarded_plastic_cup]),
                                    ("", transform_item, (rubbish_bins, discarded_plastic_cup, cup_with_cockroaches, "Afer a moment, a few cockroaches cautiously approach the cup and clamber inside"))))

    elephant_enclosure.AddGoal(HaveItemsGoal(dumbo, ("", [bird_feather]),
                                            ("", print, ('The elephant takes hold of the feather with his trunk, then with a first hesitant hop, he starts running toward the edge of the enclosure. Just as he reaches it, he leaps into the air and soars over the zoo, before circling around and landing back in the enclosure "I found this really cool place. I could show you if you like"',))))
    elephant_enclosure.AddGoal(HaveItemsGoal(dumbo, ("", [bird_feather]),
                                            ("", dumbo.SetDescription, ('An elephant triumphantly holding a feather in his trunk. He periodically soars up and circles the zoo before swooping back down. "I can show you this cool place I found"',))))

    giraffe_enclosure.AddGoal(HaveItemsGoal(giraffe, ("", [spectacles]),
                                            ("", print, ('Once the giraffe has the spectacles settled on her nose, she looks at you slyly. "One of the exhibits is currently closed (I think they\'re visiting another zoo), but I distinctly saw the keycode to open the door in the promenade"',))))
    giraffe_enclosure.AddGoal(HaveItemsGoal(giraffe, ("", [spectacles]),
                                            ("", africa_promenade.SetDescription, ("The promenade for the Africa Exhibit. Weight limit: 6 tonnes. You notice a gate with a keypad leading to a closed off part of the park",))))
    meerkat_enclosure.AddGoal(HaveItemsGoal(meerkat_enclosure, ("", [step_ladder]),
                                            ("", meerkat_enclosure.SetDescription, ("The enclosure where the meerkats are currently residing. You can see some kind of rope hanging over the back fence of the cage.",))))
    meerkat_enclosure.AddGoal(HaveItemsGoal(meerkat_enclosure, ("", [step_ladder]),
                                            ("", meerkat_enclosure.AddNeighbor, (meerkat_cage, Door(meerkat_enclosure, meerkat_cage)))))
    meerkat_enclosure.AddGoal(HaveItemsGoal(player, ("", [loose_paper]),
                                            ("", transform_item, (player, loose_paper, map_part1, "Looking at the piece of paper, it turns out to have been half of a treasure map"))))
    meerkat_enclosure.AddGoal(HaveItemsGoal(player, ("", [map_part1, map_part2]),
                                    ("", transform_items, (player, [map_part1, map_part2], treasure_map, "Putting the two map halves together, you manage to reconstruct the whole map. It seems to point to something in the Prairie Exhibit"))))
    meerkat_cage.AddGoal(HaveItemsGoal(player, ("", [main_cable]), ("", meerkat_enclosure.SetDescription, ("The enclosure where the meerkats are currently residing.",))))

    penguin_enclosure.AddGoal(HaveItemsGoal(mumble, ("", [crutches]),
                                            ("", polar_promenade.AddNeighbor, (sauna, Door(polar_promenade, sauna)))))
    sea_otter_enclosure.AddGoal(HaveItemsGoal(sea_otters, ("", [oyster_knife]),
                                            ("", sea_otters.SetDescription, ("A raft of sea otters lying on their backs in the water, prying oysters open with an oyster knife",))))
    sauna.AddGoal(HaveItemsGoal(sauna, ("", [stones]),
                                ("", transform_item, (sauna, snow, polar_token, "Once you replaced the stones and stoked the furnace, the snow begins to melt, creating the densest steam you've ever seen. It's difficult to spot, but there's something gleaming on the floor"))))
    sauna.AddGoal(HaveItemsGoal(sauna, ("", [stones]),
                                ("", sauna.SetDescription, ("A sauna, perfect for enduring the cold polar days. With the hot stones restored, it's cozier (and steamier) than ever",))))

    sonoran_desert_room.AddGoal(HaveItemsGoal(wile_e_coyote, ("", [lox]),
                                            ("", remove_character, (sonoran_desert_room, wile_e_coyote, "The Coyote uses the liquid oxygen to fuel his rocket skates. He spots a Road Runner running by and engages his skates. He rockets after the Road Runner, but fails make the hairpin turn and crashes a hole through the cage wall"))))
    sonoran_desert_cage.AddGoal(HaveItemsGoal(sonoran_desert_cage, ("", [bird_seed]),
                                            ("", transform_item, (sonoran_desert_cage, bird_seed, desert_token, "You pour the bird seed in a pile on the rubble and step back. After a moment, the Road Runner zips out and frantically pecks through the bird seed and rubble. Once the seeds are all gone, the rubble has been strewn about, revealing something gleaming"))))

    prairie_burrowers.AddGoal(HaveItemsGoal(prairie_dogs, ("", [treasure_map]),
                                            ("", print, ('The Prairie Dogs excitedly take the map and leave without a second glance your way. You decide to wait for them to return. It\'s not long before you hear an enormous <THUD> nearby. A few of the Prairie Dogs return, chattering loudly, "Boy howdy, did we find something. I don\'t think you\'ll fit through our tunnels, but something caused a cave-in. Maybe you can find a way in that way?"',))))
    prairie_burrowers.AddGoal(HaveItemsGoal(prairie_dogs, ("", [treasure_map]),
                                            ("", prairie_predators.SetDescription, ("The area designated for the prairie predators. Not within 5 miles of a school. Something has caused a section of the walkway to collapse, leaving a large hole leading downward",))))

    north_america_room.AddGoal(HaveItemsGoal(north_america_room, ("", [bottle_cap]),
                                            ("", transform_item, (north_america_room, bottle_cap, aviary_token, "Spotting a shiny object on the ground, the raven swoops down and grabs it with a talon and then returns to his perch, though he seems to have inadvertently left something behind"))))

    amazon_room.AddGoal(HaveItemsGoal(piranha, ("", [waterproof_matches]),
                                    ("", print, ('The Piranha lights a match on a rock in the tank, then lights the fuse of his cherry bomb. He drops the bomb down a water filtration pipe. After a moment, the room vibrates and the water erupts into the air, the Piranha flying up along with it. "Ha ha, I\'m free!" The water and the Piranha splash straight back down inside the tank. "Damn it! Back to square one!" It seems the explosion shook a door labeled "Employees Only" open, in any case',))))
    amazon_room.AddGoal(HaveItemsGoal(piranha, ("", [waterproof_matches]),
                                    ("", amazon_room.SetDescription, ('The Amazonian biome, where denizens of the Amazon live. While supplies last. A door labeled "Employees Only" is ajar'))))

    africa_room.AddGoal(HaveItemsGoal(snake, ("", [hamster_plushie]),
                                    ("", print, ('The Snake swallows the "hamster" whole. He grimaces, then laughs, "Wait, that wasn\'t a hamster...Ha ha ha ha, well played. You\'d better watch your back, I\'ll be sure to repay you once I get out of here..."',))))
    south_america_room.AddGoal(HaveItemsGoal(south_america_room, ("", [dart]),
                                            ("", south_america_room.AddNeighbor, (the_dart_club, Door(south_america_room, the_dart_club)))))
    south_america_room.AddGoal(HaveItemsGoal(south_america_room, ("", [dart]),
                                            ("", print, ("The dart falls short of the dart board and strikes a knot in the wood panelling. A section of the wall slides open, revealing a hidden room",))))
    the_dart_club.AddGoal(HaveItemsGoal(player, ("", [herpetarium_token]),
                                        ("", dart_frog_elder.SetTalkLines, (["Welcome to The Dart Club", "You are always welcome here"],))))

    food_court.AddGoal(HaveItemsGoal(player, ("", [napkin]),
                                    ("", transform_item, (player, napkin, map_part2, "The drawing turns out to be part of a map"))))
    food_court.AddGoal(HaveItemsGoal(player, ("", [map_part1, map_part2]),
                                    ("", transform_items, (player, [map_part1, map_part2], treasure_map, "Putting the two map halves together, you manage to reconstruct the whole map. It seems to point to something in the Prairie Exhibit"))))

    construction_site_entrance.AddGoal(HaveItemsGoal(carpenter, ("", [spiked_coffee_cup]),
                                        ("", unlock_door, (construction_site_entrance, construction_site))))
    construction_site_entrance.AddGoal(HaveItemsGoal(carpenter, ("", [spiked_coffee_cup]),
                                    ("", remove_character, (construction_site_entrance, carpenter, 'The Carpenter turns green. "What did you put in this coffee?" He goes running for the nearest restroom as fast as he can go'))))
    construction_site_entrance.AddGoal(HaveItemsGoal(carpenter, ("", [spiked_coffee_cup]),
                                                    ("", transform_item, (construction_site_entrance, spiked_coffee_cup, refillable_cup, "The Carpenter must have dropped the empty cup as he ran off"))))
    construction_site_entrance.AddGoal(HaveItemsGoal(carpenter, ("", [spiked_coffee_cup, oyster_knife]),
                                                    ("", transform_item, (construction_site_entrance, oyster_knife, oyster_knife, "The Carpenter must have dropped his knife"))))

    utility_room.AddGoal(HaveItemsGoal(utility_room, ("", [main_cable]),
                                    ("", utility_room.SetDescription, ("The utility room built to provide power to the new zoo entrance. There are damaged wires everywhere. The main trunk cable has been replaced and the display has lit up with a message: 'Server connection failed. Factory default settings applied. Current date: 1970-01-01'",))))
    utility_room.AddGoal(HaveItemsGoal(utility_room, ("", [main_cable]),
                                    ("", update_door, (renovated_entrance, construction_site, one_way_ticket, "The turnstile won't turn unless you have a ticket"))))
    utility_room.AddGoal(HaveItemsGoal(utility_room, ("", [main_cable]),
                                    ("", update_door, (renovated_entrance, construction_site, expired_ticket, "The turnstile won't turn unless you have a ticket"))))

    renovated_entrance.AddGoal(MissingItemsGoal(player, ("", [expired_ticket]),
                                                ("", lose, (player, "You have inadvertently left the zoo using a one-way ticket. Your trip to the zoo has ended..."))))

    # Create Zoo Level
    zoo = Building("Zoo", "Creature Comforts Zoo, fun for the whole family. Come see the animals in their natural* habitats!", zoo_entrance, player)


    gift_shop.AddGoal(HaveItemsGoal(player, ("", [gift_shop_stamp_card]),
                                    ("", player.AddGoal, (HaveItemsGoal(gift_shop_stamp_card,
                                                                        ("I want to fill out the stamp card",
                                                                        [africa_stamp, polar_stamp, desert_stamp, prairie_stamp, aviary_stamp, aquarium_stamp, herpetarium_stamp]),
                                                                        ("I'll be able to get an awesome gift", gift_shop_clerk.RemoveWontTake, (gift_shop_stamp_card,))),))))
    gift_shop.AddGoal(HaveItemsGoal(player, ("", [gift_shop_stamp_card]),
                                    ("", player.AddGoal, (HaveItemsGoal(player, ("I want to turn in a completed stamp card at the gift shop", [awesome_gift]),
                                                                        ("I'll have an awesome prize", win, (player, f"Congratulations, you got an awesome prize from the zoo's gift shop"))),))))

    zoo.AddPlayerGoal(HaveItemsGoal(player, ("I want to see everything the zoo has to offer, including its gastronomic delicacies", [wool_candy, hopcorn, bison_burger, ostrich_nuggets]),
                                    ("I'll be able to enjoy it all the more", win, (player, "Congratulations, you enjoyed your day at the zoo! I hope you had a fun time too!"))))
    return zoo

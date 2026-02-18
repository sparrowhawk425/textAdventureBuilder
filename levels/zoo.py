from characters.character import Character
from characters.goal import HaveItemsGoal
from characters.goal import MissingItemsGoal
from functions.goals import add_item
from functions.goals import give_item
from functions.goals import give_updated_item
from functions.goals import transform_item
from functions.goals import update_door
from functions.goals import unlock_door
from functions.goals import remove_character
from items.item import Container
from items.item import Item
from rooms.room import Door
from rooms.room import Room
from rooms.building import Building

from characters.player import player
from characters.player import win
from characters.player import lose

# Ticket Vendor
entrance_ticket = Item("Entrance Ticket", "A ticket required for entry into the park", can_take=False)

# Human
tubman = Item("Tubman", "A $20 bill; using its official 'cool' name, of course", can_take=False)

# Health Food Vendor
wool_candy = Item("Wool Candy", "Delicious candied alpaca wool", can_take=False)
hopcorn = Item("Hopcorn", "Corns from wallaby feet, heated in salt and oil. Delectable", can_take=False)

# Gift Shop Clerk
awesome_gift = Item("Awesome Gift", "A totally awesome gift. The ultimate reward for collecting all the stamps", can_take=False)

# Dumbo

# Mumble
spiffy_shoes = Item("Spiffy Shoes", "A pair of shiny dancing shoes", can_take=False)

# Bob
green_tea = Item("Green Tea", "A mug of steaming green tea", can_take=False)

# Piranha

# Inky
odd_apple = Item("Apple", "Smelling this apple, you get a strong whiff of...horseradish?", can_take=False)

# The Toad
ruby = Item("Ruby", "This 'ruby' has a few cracks and dents in it. Totally not colored glass.", can_take=False)
master_cable = Item("Master Cable", "I'm not sure what it's for, but The Toad is really attached to it", can_take=False)

# Food Court Cafeteria Worker
refillable_cup = Item("Cup", "A refillable drink cup for use in the Food Court", can_take=False)
bison_burger = Item("Bison Burger", "It seems in poor taste, regardless whether it's truthful about its contents, though it certainly smells good", can_take=False)
ostrich_nuggets = Item("Ostrich Nuggets", "It might just be a marketing ploy. A baffling one", can_take=False)

# Sunny
teething_ring = Item("Teething Ring", "A baby's teething ring that has seen a surprising amount of use", can_take=False)

# Drinks Machine
coffee_cup = Item("Cup", "A cup of coff--Upon closer inspection, the liquid is almost, but not entirely, unlike coffee")

# Food Court Cook
cinnamon = Item("Cinnamon", "A glass spice jar, filled with cinnamon", can_take=False)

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
expired_ticket = Item("Paper Scrap", "On inspection, it's someone's ticket from a previous day.")
candy_wrapper = Item("Candy Wrapper", "A candy wrapper sticky with chocolate and caramel")
something_unmentionable = Item("Something Unmentionable", "I can't even--")
cup_with_cockroaches = Item("Plastic Cup", "A plastic cup with a few cockroaches crawling around in the bottom") # transformed from discarded plastic cup

# Gift Shop
gift_shop_stamp_card = Container("Stamp Card", "A promotional stamp card. Collect all the stamps and get a free gift!* (There's more written here, but it's too small to read)")

# Stamps
africa_stamp = Item("Giraffe Stamp", "A stamp of a giraffe")
polar_stamp = Item("Walrus Stamp", "A stamp of a walrus")
desert_stamp = Item("Scorpion Stamp", "A stamp of a scorpion")
prairie_stamp = Item("Bison Stamp", "A stamp of a bison")
aviary_stamp = Item("Falcon Stamp", "A stamp of a falcon")
aquarium_stamp = Item("Starfish Stamp", "A stamp of a starfish")
herpetarium_stamp = Item("Iguana Stamp", "A stamp of an iguana")

# Tokens
africa_token = Item("Giraffe Token", "A token with an image of a giraffe on it")
polar_token = Item("Walrus Token", "A token with an image of a walrus on it")
desert_token = Item("Scorpion Token", "A token with an image of a scorpion")
prairie_token = Item("Bison Token", "A token with an image of a bison")
aviary_token = Item("Falcon Token", "A token with an image of a falcon")
aquarium_token = Item("Starfish Token", "A token with an image of a starfish")
herpetarium_token = Item("Iguana Token", "A token with an image of an iguana")

dirty_token = Item("Dirty Token", "A dirt-encrusted token. You can't clean the dirt off and you can't see what image is on it")

# Elephant Enclosure
peanut_shells = Item("Peanut Shells", "A scattered pile of peanut shells. Hope you aren't allergic")

# Meerkat Cage
main_cable = Item("Cable", "A high voltage power cable")

# North America Room
bird_feather = Item("Bird Feather", "A feather dropped from a bird, possibly a crow or raven")

# Amazon Room
one_way_ticket = Item("Old Ticket", "An expired ticket")

# Food Court Seating Area
food_tray = Item("Food Tray", "A plastic tray for carrying food around the food court")

# Food Court Refill Station
spiked_coffee_cup = Item("Cup", "A cup filled with spiked not-coffee", can_take=False)

# Food Court Kitchen
vinegar = Item("Vinegar", "Bottle half-full of white vinegar")
oyster_sauce = Item("Oyster Sauce", "A bottle of oyster sauce.", can_take=False)

# Utility Room
step_ladder = Item("Step Ladder", "A step ladder. Useful for getting a step up")



# Characters

ticket_vendor = Character("Ticket Vendor", "In charge of selling tickets and admitting entrance to the zoo", items=[entrance_ticket], talk_lines=["Get yer tickets here...", "$20 for a ticket"])
human = Character("Human", "This is totally a human being. Not five meerkats standing on each other's shoulders in an overcoat. Defintely not that.",
                  items=[tubman], talk_lines=["We--I am a totally real human. Just like you.", "We aren't breakin--I am just enjoying the weather among these loud, smelly hrududus..."])
health_food_vendor = Character("Health Food Vendor", "Vendor with a stall selling 'healthy' things to eat. Absolutely no cotton candy, popcorn or soda-pops. Not a one.", items=[],
                               talk_lines=["Get health food here!", "Only healthy food for discerning patrons!", "Optimistic prices!"])
gift_shop_clerk = Character("Gift Shop Clerk", "The clerk behind the register. Despite all the bustle around her, she seems incredibly bored.", items=[],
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
piranha = Character("Piranha", "A small fish from the Amazon with incredibly sharp teeth and a bad attitude", items=[], talk_lines=["Nobody told me this would be a one-way ticket!"])
snake = Character("Snake", "A python of moderate size. He sizes you up, but you're a little big for his taste. He's having a bad day, all around",
                  items=[], talk_lines=["I can crack any lock! So of course they put me in an enclosure without **any** locks!"])
wolf = Character("Wolf", "A timberwolf with a silvery coat. He gives you a sly look. I have a bad feeling about this one", items=[],
                 talk_lines=["One day, I'm going to be known as the greatest wolf in heistory"])
great_white_shark = Character("Great White Shark", "A great white shark swimming around a tiny enclosure. It looks like, if he had hair, he'd be having a bad hair day. You're not sure how you can tell...",
                              items=[], talk_lines=["You only think I'm a Great White because that's the role they want me to play..."])
tarantula = Character("Tarantula", "A large tarantula spider. She seems to be dancing badly to a frantic tune; her legs constantly tripping over each other", items=[],
                      talk_lines=["I can totally hack it...", "The jokes on them anyway, my venom's not even deadly"])


meerkats = Character("Meerkats", "This is the meerkats living in the meerkat enclosure. It's not a hastily painted cardboard cut-out. That would be absurd.", items=[], talk_lines=[])
dumbo = Character("Jumbo Jr", "This elephant with large ears stands close to the walkway, staring forlornly at the sky and twitching his trunk in agitation", items=[],
                   talk_lines=["You haven't seen the pink elephants anywhere, have you?", "Why do the birds get all the fun?"])

mumble = Character("Mumble", "A dejected looking penguin with braces on both legs. He sits glumly on the edge of his enclosure", items=[spiffy_shoes],
                   talk_lines=["Do I LOOK happy to you?", "I should never have gone on that journey. It was just a ring..."])
bob = Character("Bob", "A large polar bear wearing sunglasses reclines in his enclosure", items=[green_tea],
                talk_lines=["Honestly, I prefer tea...", "It's so awkward being put so close to the penguins. We're not even from the same hemisphere!"])

raven = Character("The Raven", "A raven roosts on a bust of the goddess Athena overlooking the entryway. He's clutching something shiny in his talon", items=[aviary_token], talk_lines=["Nevermore", "Lenore?"])

incredibly_deadly_viper = Character("Inky", "This is the incredibly deadly viper and he's utterly terrifying. You should run the other way. Immediately", items=[odd_apple],
                                    talk_lines=["Calm down. This is all a simple misunderstanding...", "<sigh> I really hate pranks", "I could use something to bite"])
the_toad = Character("The Toad", "A puffed up and pompous cane toad. We are not amused", items=[ruby, master_cable],
                     talk_lines=["My master plan will soon come to fruition...", "One day, the King will remember me...", "I know you'll find this diverting"])

cafeteria_worker = Character("Cafeteria Worker", "A bland cafeteria worker. I'm sure the food has more flavor", items=[refillable_cup, bison_burger, ostrich_nuggets],
                             talk_lines=["Lunch, get yer lunch here!", "I'm not salty!"])
sunny = Character("Sunny", "A toddler with a sunny disposition to go along with her name. She has an impressive set of incisors, which she enjoys showing off. Her siblings seem to be preoccupied",
                  items=[teething_ring], talk_lines=["Looking for...good...bites"])
drinks_machine = Character("Drinks Machine", "The drinks machine at the Refilling Station. However, it seems to be broken; only the hot coffee nozzle seems to be working",
                           items=[], talk_lines=["Share and Enjoy!"])
cook = Character("Cook", "A busy cook frantically preparing food for the food court patrons. She seems too distracted to pay you much attention", items=[cinnamon],
                 talk_lines=["You don't belong back here", "I'm terribly, terribly busy"])

#TODO: trade game
raffle_machine = Character("Raffle Machine", "A machine offering a chance for a prize based on your ticket number", items=[],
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
captain_sham = Character("Captain Sham", "A ship captain visiting the Aquarium. He has a peg leg, in this day and age. You get a sense of déjà vu", items=[],
                         talk_lines=["Avast! Have ye seen three young fishies around these parts?"])
stephano = Character("Herpetologist", "A member of a herpetological society. He seems vaguely familiar", items=[], talk_lines=["Have you seen three...lizards running around here?"])



# Rooms

zoo_entrance = Room("Zoo Entrance", "The entrance to the zoo. There's a gigantic sign emblazoned with the zoo's name: Creature Comforts Zoo. So many places to go. So many things to see. None of them being moral quandaries, of course",
                    character=ticket_vendor, items=[], neighbors=[])
parking_lot = Room("Parking Lot", "The parking lot outside the zoo. It's almost full. Fortunately you take mass transit meaning you didn't need to cicle endlessly searching for a spot...Um, why are you here?",
                   character=human, items=[discarded_plastic_cup], neighbors=[zoo_entrance])
rubbish_bins = Room("Rubbish Area", "The zoo's rubbish bins located next to the parking lot, though separated enough that the stench doesn't reach. Far. There are some cockroaches crawling around under the bins",
                    items=[burger_wrapper, flattened_water_bottle, expired_ticket, candy_wrapper, something_unmentionable], neighbors=[parking_lot])
main_promenade = Room("Main Promenade", "The main promenade providing access to each section of the park. It's packed with people moving about in all directions. You can see the entrances to all the other areas of the park here, along with the food court and the gift shop. The gift shop has some special promotion in the display window",
                      character=health_food_vendor, items=[], neighbors=[])
main_promenade.AddNeighbor(zoo_entrance, Door(main_promenade, zoo_entrance, is_locked=True, key=entrance_ticket,
                                              unlock_str="The turnstile rotates, allowing you to pass through", locked_str="The turnstile won't turn unless you have a ticket"))
gift_shop = Room("Gift Shop", "'Get yer kitsch. Get yer kitsch here.' Every amusement park needs one of these. It's packed to the gills with people and garish stuffed toys and other animal paraphernlia. The featured display has some kind of stamp card",
                 character=gift_shop_clerk, items=[gift_shop_stamp_card], neighbors=[main_promenade])

africa_exhibit_entrance = Room("Africa Entrance", "The African Exhibit where all the stereotypically African animals reside. (In reality, most hail from Georgia)",
                               character=africa_exhibit_stamp_machine, items=[dirty_token], neighbors=[main_promenade])
africa_promenade = Room("Africa Promenade", "The promenade for the Africa Exhibit. Weight limit: 6 tonnes", character=coach_genghis, items=[], neighbors=[africa_exhibit_entrance])
meerkat_enclosure = Room("Meerkat Enclosure", "The enclosure where the meerkats are currently residing. You can see some kind of rope hanging over the back fence of the cage, but the enclosure wall is out of reach",
                         character=meerkats, items=[], neighbors=[africa_promenade])
meerkat_cage = Room("Meerkat Cage", "The inside of the meerkat cage. Now you're trapped and you'll never get out. Oh wait, meerkats can't climb a three foot wall. I guess you're okay",
                    items=[main_cable], neighbors=[])
elephant_enclosure = Room("Elephant Enclosure", "The enclosure for the majestic African elephants. Don't jump in all at once", character=dumbo, items=[peanut_shells], neighbors=[africa_promenade, meerkat_enclosure])

polar_exhibit_entrance = Room("Polar Entrance", "The Polar Exhibit, showcasing the animals from colder climes. So cool!", character=polar_exhibit_stamp_machine,
                              items=[], neighbors=[main_promenade])
polar_promenade = Room("Polar Promenade", "The promenade for the Polar Exhibit. It's quite divisive", character=detective_dupin, items=[], neighbors=[polar_exhibit_entrance])
penguin_enclosure = Room("Penguin Enclosure", "The enclosure for the penguins. I think I see Morgan Freeman in the bushes...", character=mumble, items=[], neighbors=[polar_promenade])
polar_bear_enclosure = Room("Polar Bear Enclosure", "The enclosure for the polar bears.", character=bob, items=[], neighbors=[polar_promenade, penguin_enclosure])
seal_enclosure = Room("Seal Enclosure", "The place to be a seal. It's got my approval", character=None, items=[], neighbors=[polar_promenade, polar_bear_enclosure])

desert_exhibit_entrance = Room("Desert Entrance", "The Desert Exhibit, for animals used to running across hot sand day in, day out.", character=desert_exhibit_stamp_machine,
                               items=[], neighbors=[main_promenade])
desert_promenade = Room("Desert Promenade", "The promenade for the Desert Exhibit. It's oddly...devoid...of people. Almost, um, what's the word?", character=shirley,
                        items=[], neighbors=[desert_exhibit_entrance])
desert_insect_room = Room("Desert Insects", "Exhibit for desert insects. This place is small time", character=tarantula, items=[], neighbors=[desert_promenade])

prairie_exhibit_entrance = Room("Prairie Entrance", "The Prairie Exhibit, where the buffalo buffalo buffalo about roaming charges and the dear deer play with the singular antelopes",
                                character=prairie_exhibit_stamp_machine, items=[], neighbors=[main_promenade])
prairie_promenade = Room("Prairie Promenade", "The promenade for the Prairie Exhibit. Someone's built a little house here...", character=mattathias,
                         items=[], neighbors=[prairie_exhibit_entrance])
prairie_predators = Room("Prairie Predators", "The area designated for the prairie predators. Not within 2 miles of a school", character=wolf, items=[], neighbors=[prairie_promenade])
prairie_bison = Room("Bison Enclosure", "The enclosure for the bison and other non-carnivorous prairie animals", character=None, items=[], neighbors=[prairie_promenade, prairie_predators])
prairie_burrowers = Room("Prairie Burrowers", "The enclosure for the burrowers of the prairie. Get ready to dig in", character=None, items=[], neighbors=[prairie_promenade, prairie_bison])

aviary_entrance = Room("Aviary Entrance", "Entrance to the Aviary, home to birds of all varieties. I'm all atwitter!", character=aviary_stamp_machine,
                       items=[], neighbors=[main_promenade])
aviary_promenade = Room("Aviary Promenade", "The promenade for the Aviary. You must realize by now, I'm just winging it", character=gunther,
                        items=[], neighbors=[aviary_entrance])
north_america_room = Room("North American Birds", "The enclosure for the birds of North America. They seem to be birdcalling it in here...", character=raven, items=[bird_feather],
                          neighbors=[aviary_promenade])
tropical_rainforest_room = Room("Tropical Birds", "The enclosure for tropical birds and plants. There's a painting of a goat on one end the room and a crab on the other",
                                character=None, items=[], neighbors=[aviary_promenade, north_america_room])

aquarium_entrance = Room("Aquarium Entrance", "The entrance to the Aquarium. Seems fishy...", character=aquarium_stamp_machine, items=[], neighbors=[main_promenade])
aquarium_promenade = Room("Aquarium Promenade", "The promenade for all the rooms of the aquarium. Finally", character=captain_sham, items=[], neighbors=[aquarium_entrance])
freshwater_room = Room("Freshwater Fish", "The freshwater biome, where the fish and other underwater denizens enjoy a low-sodium diet", character=None, items=[], neighbors=[aquarium_promenade])
amazon_room = Room("Amazon Room", "The Amazonian biome, where denizens of the Amazon live. While supplies last", character=piranha, items=[one_way_ticket], neighbors=[aquarium_promenade, freshwater_room])
coastal_room = Room("Coastal Room", "The coastal biome. A place for ocean denizens that stick to the shallow end", character=None, items=[], neighbors=[aquarium_promenade])
ocean_room = Room("Ocean Room", "The ocean biome. A place for all the critters of the deep. It's all so profound.", character=great_white_shark, items=[],
                  neighbors=[aquarium_promenade, coastal_room])

herpetarium_entrance = Room("Herpetarium Entrance", "The entrance to the Herpetarium, where the reptiles and amphibians live. The scale of this place!", character=herpetarium_stamp_machine,
                            items=[], neighbors=[main_promenade])
herpetarium_promenade = Room("Herpetarium Promenade", "The promenade for the Herpetarium. Slither on through", character=stephano, items=[], neighbors=[herpetarium_entrance])
reptile_room = Room("Reptile Room", "Oddly unspecific, it's home to all manner of our scaly friends, even the most terrifying of them all, the Incredibly Deadly Viper",
                    character=incredibly_deadly_viper, items=[], neighbors=[herpetarium_promenade])
amphibian_room = Room("Amphibian Room", "Not to be outdone, the amphibians had to have their own room too", character=the_toad, items=[], neighbors=[herpetarium_promenade, reptile_room])
africa_room = Room("Africa Room", "Room for African reptiles. Clearly they're too good to reside with their brethren in the Africa Exhibit", character=snake,
                   items=[], neighbors=[herpetarium_promenade])
south_america_room = Room("South American Room", "Room featuring South American reptiles and amphibians. Tree frogs and boa constrictors. They even have a dart board",
                          character=None, items=[], neighbors=[herpetarium_promenade, africa_room])

food_court = Room("Food Court", "Of course, the other captive audience needs food too. At completely reasonable prices. There are public restrooms here, a seating area and a kitchen where the food is prepared",
                  character=cafeteria_worker, items=[], neighbors=[main_promenade])
food_court_seating_area = Room("Seating Area", "The seating area for the food court. There are various groups and families sitting here eating or waiting for food. Three unattended children stand out: a teenage girl with her hair tied up with a ribbon while fiddling with something on the table, a glasses-clad boy with his nose in a dusty tome, and a toddler. She flashes an impressive toothy grin when you look at her",
                    character=sunny, items=[food_tray], neighbors=[food_court, main_promenade])
food_court_refill_station = Room("Refill Station", "A drinks station for refilling drinks, so long as you have a cup.", character=drinks_machine, items=[], neighbors=[food_court, food_court_seating_area])
food_court_kitchen = Room("Kitchen", "A hectic food court kitchen. There's only one cook working back here, slinging burgers (literally) and other food items at the serving counter", character=cook,
                          items=[vinegar, oyster_sauce], neighbors=[food_court])

east_promenade = Room("East Promenade", "The promenade along the eastern edge of the park. You can reach several of the exhibits from here", character=raffle_machine, items=[],
                      neighbors=[polar_promenade, aquarium_promenade, desert_promenade])
west_promenade = Room("West Promenade", "The promenade along the western edge of the park. You can reach several of the exhibits from here", items=[abe],
                      neighbors=[aviary_promenade, africa_promenade, herpetarium_promenade])

construction_site_entrance = Room("Construction Site Entrance", "Part of the zoo is currently cordoned off and undergoing renovations. The fencing seems hastily erected and there is a gap between a couple of sections",
                         character=carpenter, items=[], neighbors=[prairie_promenade])
construction_site = Room("Construction Site", "The construction site at the zoo. It seems they're building a second entrance to let even more people into the park. The new turnstiles have been installed and a technician is working on them.",
                         character=technician, items=[], neighbors=[])
construction_site.AddNeighbor(construction_site_entrance, Door(construction_site, construction_site_entrance, is_locked=True,
                                                               unlock_str="You slip through the gap in the fencing", locked_str="The Carpenter glares at you"))
utility_room = Room("Utility Room", "The utility room built to provide power to the new zoo entrance. There are damaged wires everywhere. The main trunk cable is missing and a display interface on the wall is dark",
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

gift_shop_clerk.AddGoal(HaveItemsGoal(gift_shop_clerk, ("<sigh> give me a completed stamp card", [gift_shop_stamp_card]),
                                      ("you will get a...totally awesome prize", give_item, (gift_shop_clerk, player, awesome_gift))))

# TODO: pick starting trade item
raffle_machine.AddGoal(HaveItemsGoal(raffle_machine, ("your ticket could be a winner", [entrance_ticket]),
                                     ("win a prize", give_item, (raffle_machine, player, "TODO: trade item"))))

cafeteria_worker.AddGoal(HaveItemsGoal(cafeteria_worker, ("$5 for drinks. Free refills!", [abe]),
                                       ("here's your cup", give_item, (cafeteria_worker, player, refillable_cup))))
sunny.AddGoal(HaveItemsGoal(sunny, ("good bites need...cinnamon", [cinnamon]),
                            ("my friend Inky likes biting", give_item, (sunny, player, teething_ring))))
drinks_machine.AddGoal(HaveItemsGoal(drinks_machine, ("insert cup to fill", [refillable_cup]),
                                     ("Share and Enjoy!", give_updated_item, (drinks_machine, player, refillable_cup, spiked_coffee_cup, "A hot, dark liquid sprays out of the nozzle into the cup"))))
cook.AddGoal(HaveItemsGoal(cook, ("I need the perfect ingredient to really make my food pop", ["TODO"]),
                           ("you can have this cinnamon, it's highly overrated anyway", give_item, (cook, player, cinnamon))))

carpenter.AddGoal(HaveItemsGoal(carpenter, ("I could use some coffee", [coffee_cup]),
                                ("I'd be happier", give_updated_item, (carpenter, player, coffee_cup, refillable_cup, 'In one long slurp, the Carpenter drinks the contents of the cup and hands the cup back. "Thanks!"'))))


fulfillment = Item("Fulfillment", "Something The Toad will never have", can_take=False)
contentment = Item("Contentment", "Something else The Toad will never find", can_take=False)
the_toad.AddGoal(HaveItemsGoal(the_toad, ("I will have what's rightfully mine", [fulfillment, contentment]),
                               ("you can have a place at my side", win, (the_toad, "You can't have done this"))))

baudelaire_fortune = Item("Baudelaire Fortune", "The fortune of the Baudelaire family", can_take=False)
coach_genghis.AddGoal(HaveItemsGoal(detective_dupin, ("I need to find three delinquent students", [baudelaire_fortune]),
                                    ("I will have everything I worked so hard for", win, (shirley, "It is a truly unfortunate event"))))
detective_dupin.AddGoal(HaveItemsGoal(shirley, ("I need to find three dangerous murder suspects", [baudelaire_fortune]),
                                      ("I will have everything I worked so hard for", win, (mattathias, "It is a truly unfortunate event"))))
shirley.AddGoal(HaveItemsGoal(mattathias, ("I really need to find those workers", [baudelaire_fortune]),
                              ("I will have everything I worked so hard for", win, (gunther, "It is a truly unfortunate event"))))
mattathias.AddGoal(HaveItemsGoal(gunther, ("I need to find those patients", [baudelaire_fortune]),
                                 ("I will have everything I worked so hard for", win, (captain_sham, "It is a truly unfortunate event"))))
gunther.AddGoal(HaveItemsGoal(captain_sham, ("Ineedtofindthoseitems", [baudelaire_fortune]),
                              ("I will have everything I worked so hard for", win, (stephano, "It is a truly unfortunate event"))))
captain_sham.AddGoal(HaveItemsGoal(stephano, ("I need to find those fishies", [baudelaire_fortune]),
                                   ("I will have everything I worked so hard for", win, (coach_genghis, "It is a truly unfortunate event"))))
stephano.AddGoal(HaveItemsGoal(coach_genghis, ("I need to find those reptiles", [baudelaire_fortune]),
                               ("I will have everything I worked so hard for", win, (detective_dupin, "It is a truly unfortunate event"))))

# Room Triggers

rubbish_bins.AddGoal(HaveItemsGoal(rubbish_bins, ("", [discarded_plastic_cup]),
                                   ("", transform_item, (rubbish_bins, discarded_plastic_cup, cup_with_cockroaches, "Afer a moment, a few cockroaches cautiously approach the cup and clamber inside"))))
meerkat_enclosure.AddGoal(HaveItemsGoal(meerkat_enclosure, ("", [step_ladder]),
                                        ("", meerkat_enclosure.AddNeighbor, (meerkat_cage, Door(meerkat_enclosure, meerkat_cage)))))
meerkat_cage.AddGoal(HaveItemsGoal(player, ("", [main_cable]), ("", meerkat_enclosure.SetDescription, ("The enclosure where the meerkats are currently residing.",))))

construction_site_entrance.AddGoal(HaveItemsGoal(carpenter, ("", [spiked_coffee_cup]),
                                    ("", unlock_door, (construction_site_entrance, construction_site))))
construction_site_entrance.AddGoal(HaveItemsGoal(carpenter, ("", [spiked_coffee_cup]),
                                ("", remove_character, (construction_site_entrance, carpenter, 'The Carpenter turns green. "What did you put in this coffee?" He goes running for the nearest restroom as fast as he can go'))))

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

zoo.AddPlayerGoal(HaveItemsGoal(player, ("I want to get something to eat at the zoo", [wool_candy, hopcorn]),
                                  ("I can enjoy looking at the animals without being hungry", win, (player, "Congratulations, you enjoyed your day at the zoo! I hope you had a fun time"))))
from characters.character import Character
from characters.character import add_item
from characters.character import give_item
from characters.goal import HaveItemsGoal
from items.item import Container
from items.item import Item
from rooms.room import Door
from rooms.room import Room
from rooms.room import transform_item
from rooms.building import Building

from characters.player import player
from characters.player import win

# Ticket Vendor
entrance_ticket = Item("Entrance Ticket", "A ticket required for entry into the park", can_take=False)

# Human
tubman = Item("Tubman", "A $20 bill; using its official 'cool' name, of course", can_take=False)

# Health Food Vendor
wool_candy = Item("Wool Candy", "Delicious candied alpaca wool", can_take=False)
hopcorn = Item("Hopcorn", "Corns from wallaby feet, heated in salt and oil. Delectable", can_take=False)

# Gift Shop Clerk
awesome_gift = Item("Awesome Gift", "A totally awesome gift. The ultimate reward for collecting all the stamps", can_take=False)

# Horton
dandelion = Item("Dandelion", "An odd-looking dandelion with tufts ready to go. Despite the breeze, the tufts are staying together", can_take=False)

# Mumble
spiffy_shoes = Item("Spiffy Shoes", "A pair of shiny dancing shoes", can_take=False)

# Bob
green_tea = Item("Green Tea", "A mug of steaming green tea", can_take=False)

# Inky
odd_apple = Item("Apple", "Smelling this apple, you get a strong whiff of...horseradish?", can_take=False)

# The Toad
ruby = Item("Ruby", "This 'ruby' has a few cracks and dents in it. Totally not colored glass.", can_take=False)
master_cable = Item("Master Cable", "I'm not sure what it's for, but The Toad is really attached to it", can_take=False)

# Money
vip_pass = Item("VIP Pass", "A VIP pass. The holder of this pass can get free refreshments from zoo vendors", can_take=False) # secret

# Parking Lot
discarded_plastic_cup = Item("Plastic Cup", "A discarded plastic cup that someone dropped on the ground instead of throwing away. There's still a little residue in the bottom")

# Rubbish Bins
expired_ticket = Item("Expired Ticket", "Someone's ticket from a previous day. It must have fallen out of the bins")
cup_with_cockroaches = Item("Plastic Cup", "A plastic cup with a few cockroaches crawling around in the bottom") # transformed from discarded plastic cup

# Gift Shop
gift_shop_stamp_card = Container("Stamp Card", "A promotional stamp card. Collect all the stamps and get a free gift!* (There's more written here, but it's too small to read)")

# Stamps
africa_stamp = Item("Africa Stamp", "A stamp of a giraffe")
polar_stamp = Item("Polar Stamp", "A stamp of a walrus")
desert_stamp = Item("Desert Stamp", "A stamp of a scorpion")
prairie_stamp = Item("Prairie Stamp", "A stamp of a bison")
aviary_stamp = Item("Aviary Stamp", "A stamp of a falcon")
aquarium_stamp = Item("Aquarium Stamp", "A stamp of a starfish")
herpetarium_stamp = Item("Herpetarium Stamp", "A stamp of an iguana")

# Tokens
africa_token = Item("Africa Token", "A token for the Africa Stamp Machine")
polar_token = Item("Polar Token", "A token for the Polar Stamp Machine")
desert_token = Item("Desert Token", "A token for the Desert Stamp Machine")
prairie_token = Item("Prairie Token", "A token for the Prairie Stamp Machine")
aviary_token = Item("Aviary Token", "A token for the Aviary Stamp Machine")
aquarium_token = Item("Aquarium Token", "A token for the Aquarium Stamp Machine")
herpetarium_token = Item("Herpetarium Token", "A token for the Herpetarium Stamp Machine")

# Elephant Enclosure
peanut_shells = Item("Peanut Shells", "A scattered pile of peanut shells. Hope you aren't allergic")

ticket_vendor = Character("Ticket Vendor", "In charge of selling tickets and admitting entrance to the zoo", items=[entrance_ticket], talk_lines=["Get yer tickets here...", "$20 for a ticket"])
human = Character("Human", "This is totally a human being. Not five meerkats standing on each other's shoulders in an overcoat. Defintely not that.",
                  items=[tubman], talk_lines=["We--I am a totally real human. Just like you.", "We aren't breaking out--I am just enjoying the weather among these loud, smelly hrududus..."])
health_food_vendor = Character("Health Food Vendor", "Vendor with a stall selling 'healthy' things to eat. Absolutely no cotton candy, popcorn or soda-pops. Not a one.", items=[],
                               talk_lines=["Get health food here!", "Only healthy food for discerning patrons!", "Optimistic prices!"])
gift_shop_clerk = Character("Gift Shop Clerk", "The clerk behind the register. Despite all the bustle around her, she seems incredibly bored.", items=[awesome_gift],
                            talk_lines=["Come on...buy stuff...or don't", "I can't believe I left my charger at home..."])
gift_shop_clerk.AddWontTake(gift_shop_stamp_card)

africa_exhibit_stamp_machine = Character("Stamp Machine", "A stamp machine for the Gift Shop promo. Give it a token, get a stamp",
                                         items=[], talk_lines=["Insert one token, insert your card, get my stamp"])
polar_exhibit_stamp_machine = Character("Stamp Machine", "A stamp machine for the Gift Shop promo. Give it a token, get a stamp",
                                         items=[], talk_lines=["Insert one token, insert your card, get my stamp"])
desert_exhibit_stamp_machine = Character("Stamp Machine", "A stamp machine for the Gift Shop promo. Give it a token, get a stamp",
                                         items=[], talk_lines=["Insert one token, insert your card, get my stamp"])
prairie_exhibit_stamp_machine = Character("Stamp Machine", "A stamp machine for the Gift Shop promo. Give it a token, get a stamp",
                                         items=[], talk_lines=["Insert one token, insert your card, get my stamp"])
aviary_stamp_machine = Character("Stamp Machine", "A stamp machine for the Gift Shop promo. Give it a token, get a stamp",
                                         items=[], talk_lines=["Insert one token, insert your card, get my stamp"])
aquarium_stamp_machine = Character("Stamp Machine", "A stamp machine for the Gift Shop promo. Give it a token, get a stamp",
                                         items=[], talk_lines=["Insert one token, insert your card, get my stamp"])
herpetarium_stamp_machine = Character("Stamp Machine", "A stamp machine for the Gift Shop promo. Give it a token, get a stamp",
                                         items=[], talk_lines=["Insert one token, insert your card, get my stamp"])

meerkats = Character("Meerkats", "This is the meerkats living in the meerkat enclosure. It's not a hastily painted cardboard cut-out. That would be absurd.", items=[], talk_lines=[])
horton = Character("Horton", "This elephant stands close to the walkway, holding a dandelion tuft in his trunk", items=[dandelion],
                   talk_lines=["Yes, I totally agree, they look rid--Oh, hullo there, I didn't see you walk up", "No need to shout, I'm not deaf"])

mumble = Character("Mumble", "A dejected looking penguin with braces on both legs. He sits glumly on the edge of his enclosure", items=[spiffy_shoes],
                   talk_lines=["Do I LOOK happy to you?", "I should never have gone on that journey. It was just a ring..."])
bob = Character("Bob", "A large polar bear wearing sunglasses reclines in his enclosure", items=[green_tea],
                talk_lines=["Honestly, I prefer tea...", "It's so awkward being put so close to the penguins. We're not even from the same hemisphere!"])

cafeteria_worker = Character("Cafeteria Worker", "A bland cafeteria worker. I'm sure the food has more flavor", items=[], talk_lines=["Lunch, get yer lunch here!"])

piranha = Character("Piranha", "A small fish from the Amazon with incredibly sharp teeth and a bad attitude", items=[], talk_lines=["Nobody told me this would be a one-way ticket!"])
snake = Character("Snake", "A python of moderate size. He sizes you up, but you're a little big for his taste. He's having a bad day, all around",
                  items=[], talk_lines=["I can crack any lock! So of course they put me in an enclosure without **any** locks!"])
wolf = Character("Wolf", "A timberwolf with a silvery coat. He gives you a sly look. I have a bad feeling about this one", items=[],
                 talk_lines=["One day, I'm going to be known as the greatest wolf in heistory"])
great_white_shark = Character("Great White Shark", "A great white shark swimming around a tiny enclosure. It looks like, if he had hair, he'd be having a bad hair day. You're not sure how you can tell...",
                              items=[], talk_lines=["You only think I'm a Great White because that's the role they want me to play..."])
tarantula = Character("Tarantula", "A large tarantula spider. She seems to be dancing badly to a frantic tune; her legs constantly tripping over each other", items=[],
                      talk_lines=["I can totally hack it...", "The jokes on them anyway, I'm not even venomous"])

incredibly_deadly_viper = Character("Inky", "This is the incredibly deadly viper and he's utterly terrifying. You should run the other way. Immediately", items=[odd_apple],
                                    talk_lines=["Calm down. This is all a simple misunderstanding...", "<sigh> I really hate pranks"])
the_toad = Character("The Toad", "A puffed up and pompous cane toad. We are not amused", items=[ruby, master_cable],
                     talk_lines=["My master plan will soon come to fruition...", "One day, the King will remember me...", "I know you'll find this diverting"])


zoo_entrance = Room("Zoo Entrance", "The entrance to the zoo. There's a gigantic sign emblazoned with the zoo's name: Creature Comforts Zoo. So many places to go. So many things to see. None of them being moral quandaries, of course",
                    character=ticket_vendor, items=[], neighbors=[])
parking_lot = Room("Parking Lot", "The parking lot outside the zoo. It's almost full. Fortunately you take mass transit meaning you didn't need to cicle endlessly searching for a spot...Um, why are you here?",
                   character=human, items=[discarded_plastic_cup], neighbors=[zoo_entrance])
rubbish_bins = Room("Rubbish Area", "The zoo's rubbish bins located next to the parking lot, though separated enough that the stench doesn't reach. Far. There are some cockroaches crawling around under the bins",
                    items=[expired_ticket], neighbors=[parking_lot])
main_promenade = Room("Main Promenade", "The main promenade providing access to each section of the park. It's packed with people moving about in all directions. You can see the entrances to all the other areas of the park here, along with the food court and the gift shop. The gift shop has some special promotion in the display window",
                      character=health_food_vendor, items=[], neighbors=[])
main_promenade.AddNeighbor(zoo_entrance, Door(main_promenade, zoo_entrance, is_locked=True, key=entrance_ticket,
                                              unlock_str="The turnstile rotates, allowing you through", locked_str="The turnstile won't turn unless you have a ticket"))
gift_shop = Room("Gift Shop", "'Get yer kitsch. Get yer kitsch here.' Every amusement park needs one of these. It's packed to the gills with people and garish stuffed toys and other animal paraphernlia. The featured display has some kind of stamp card",
                 character=gift_shop_clerk, items=[gift_shop_stamp_card], neighbors=[main_promenade])

africa_exhibit_entrance = Room("Africa Exhibit Entrance", "The African Exhibit where all the stereotypically African animals reside. (In reality, most hail from Georgia)",
                               character=africa_exhibit_stamp_machine, items=[], neighbors=[main_promenade])
africa_promenade = Room("Africa Promenade", "The promenade for the Africa Exhibit. Weight limit: 6 tonnes", character=None, items=[], neighbors=[africa_exhibit_entrance])
meerkat_enclosure = Room("Meerkat Enclosure", "The enclosure where the meerkats are currently residing", character=meerkats, items=[], neighbors=[africa_promenade])
elephant_enclosure = Room("Elephant Enclosure", "The enclosure for the majestic African elephants. Don't jump in all at once", character=horton, items=[peanut_shells], neighbors=[africa_promenade])

polar_exhibit_entrance = Room("Polar Exhibit Entrance", "The Polar Exhibit, showcasing the animals from colder climes. So cool!", character=polar_exhibit_stamp_machine,
                              items=[], neighbors=[main_promenade])
polar_promenade = Room("Polar Promenade", "The promenade for the Polar Exhibit. It's quite divisive", character=None, items=[], neighbors=[polar_exhibit_entrance])
penguin_enclosure = Room("Penguin Enclosure", "The enclosure for the penguins. I think I see Morgan Freeman in the bushes...", character=mumble, items=[], neighbors=[polar_promenade])

desert_exhibit_entrance = Room("Desert Exhibit Entrance", "The Desert Exhibit, for animals used to running across hot sand day in, day out.", character=desert_exhibit_stamp_machine,
                               items=[], neighbors=[main_promenade])
desert_promenade = Room("Desert Promenade", "The promenade for the Desert Exhibit. It's oddly...devoid...of people. Almost, um, what's the word?", character=None, items=[], neighbors=[desert_exhibit_entrance])
desert_insect_room = Room("Desert Insects", "Exhibit for desert insects. This place is small time", character=tarantula, items=[], neighbors=[desert_promenade])

prairie_exhibit_entrance = Room("Prairie Exhibit Entrance", "The Prairie Exhibit, where the buffalo buffalo buffalo about roaming charges and the dear deer play with the singular antelopes",
                                character=prairie_exhibit_stamp_machine, items=[], neighbors=[main_promenade])
prairie_promenade = Room("Prairie Promenade", "The promenade for the Prairie Exhibit. Someone's built a little house here...", character=None, items=[], neighbors=[prairie_exhibit_entrance])
prairie_predators = Room("Prairie Predators", "The area designated for the prairie predators. Not within 2 miles of a school", character=wolf, items=[], neighbors=[prairie_promenade])

aviary_entrance = Room("Aviary Entrance", "Entrance to the Aviary, home to birds of all varieties. I'm all atwitter!", character=aviary_stamp_machine,
                       items=[], neighbors=[main_promenade])
aviary_promenade = Room("Aviary Promenade", "The promenade for the Aviary. You must realize by now, I'm just winging it", character=None, items=[], neighbors=[aviary_entrance])

aquarium_entrance = Room("Aquarium Entrance", "The entrance to the Aquarium. Seems fishy...", character=aquarium_stamp_machine, items=[], neighbors=[main_promenade])
aquarium_promenade = Room("Aquarium Promenade", "The promenade for all the rooms of the aquarium. Finally", character=None, items=[], neighbors=[aquarium_entrance])
amazon_room = Room("Amazon Room", "The Amazonian biome, where denizens of the Amazon live. While supplies last", character=piranha, items=[], neighbors=[aquarium_promenade])
ocean_room = Room("Ocean Room", "The ocean biome. A place for all the critters of the deep. It's all so profound.", character=great_white_shark, items=[], neighbors=[aquarium_promenade])

herpetarium_entrance = Room("Herpetarium Entrance", "The entrance to the Herpetarium, where the reptiles and amphibians live. The scale of this place!", character=herpetarium_stamp_machine,
                            items=[], neighbors=[main_promenade])
herpetarium_promenade = Room("Herpetarium Promenade", "The promenade for the Herpetarium. Slither on through", character=None, items=[], neighbors=[herpetarium_entrance])
reptile_room = Room("Reptile Room", "Oddly unspecific, it's home to all manner of our scaly friends, even the most terrifying of them all, the Incredibly Deadly Viper",
                    character=incredibly_deadly_viper, items=[], neighbors=[herpetarium_promenade])
amphibian_room = Room("Amphibian Room", "Not to be outdone, the amphibians had to have their own room too", character=the_toad, items=[], neighbors=[herpetarium_promenade])
africa_room = Room("Africa Room", "Room for African reptiles. Clearly they're too good to reside with their brethren in the Africa Exhibit", character=snake,
                   items=[], neighbors=[herpetarium_promenade])

food_court = Room("Food Court", "Of course, the other captive audience needs food too. At completely reasonable prices.", character=cafeteria_worker, items=[], neighbors=[main_promenade])

ticket_vendor.AddGoal(HaveItemsGoal(ticket_vendor, ("$20 for a ticket. No entry without a ticket", [tubman]),
                                    ("You may enter", give_item, (ticket_vendor, player, entrance_ticket))))
human.AddGoal(HaveItemsGoal(human, ("We're--Ah, I, am hungry. I--could use a snack. A human snack of course. Not tasty cockroaches. No not that.", [cup_with_cockroaches]),
                            ("You can have this very real ticket to the pris--zoo, the zoo, yes", give_item, (human, player, tubman))))

africa_exhibit_stamp_machine.AddGoal(HaveItemsGoal(africa_exhibit_stamp_machine, ("Insert a token and your stamp card", [africa_token, gift_shop_stamp_card]),
                                                   ("Get a stamp", add_item, (africa_exhibit_stamp_machine, africa_stamp, gift_shop_stamp_card, player))))
polar_exhibit_stamp_machine.AddGoal(HaveItemsGoal(polar_exhibit_stamp_machine, ("Insert a token and your stamp card", [polar_token, gift_shop_stamp_card]),
                                                   ("Get a stamp", add_item, (polar_exhibit_stamp_machine, polar_stamp, gift_shop_stamp_card, player))))
desert_exhibit_stamp_machine.AddGoal(HaveItemsGoal(desert_exhibit_stamp_machine, ("Insert a token and your stamp card", [desert_token, gift_shop_stamp_card]),
                                                   ("Get a stamp", add_item, (desert_exhibit_stamp_machine, desert_stamp, gift_shop_stamp_card, player))))
prairie_exhibit_stamp_machine.AddGoal(HaveItemsGoal(prairie_exhibit_stamp_machine, ("Insert a token and your stamp card", [prairie_token, gift_shop_stamp_card]),
                                                   ("Get a stamp", add_item, (prairie_exhibit_stamp_machine, prairie_stamp, gift_shop_stamp_card, player))))
aviary_stamp_machine.AddGoal(HaveItemsGoal(aviary_stamp_machine, ("Insert a token and your stamp card", [aviary_token, gift_shop_stamp_card]),
                                                   ("Get a stamp", add_item, (aviary_stamp_machine, aviary_stamp, gift_shop_stamp_card, player))))
aquarium_stamp_machine.AddGoal(HaveItemsGoal(aquarium_stamp_machine, ("Insert a token and your stamp card", [aquarium_token, gift_shop_stamp_card]),
                                                   ("Get a stamp", add_item, (aquarium_stamp_machine, aquarium_stamp, gift_shop_stamp_card, player))))
herpetarium_stamp_machine.AddGoal(HaveItemsGoal(herpetarium_stamp_machine, ("Insert a token and your stamp card", [herpetarium_token, gift_shop_stamp_card]),
                                                   ("Get a stamp", add_item, (herpetarium_stamp_machine, herpetarium_stamp, gift_shop_stamp_card, player))))

gift_shop_clerk.AddGoal(HaveItemsGoal(gift_shop_clerk, ("<sigh> Give me a completed stamp card", [gift_shop_stamp_card]),
                                      ("You will get a...totally awesome prize", give_item, (gift_shop_clerk, player, awesome_gift))))

fulfillment = Item("Fulfillment", "Something The Toad will never have", can_take=False)
contentment = Item("Contentment", "Something else The Toad will never find", can_take=False)
the_toad.AddGoal(HaveItemsGoal(the_toad, ("I will have what's rightfully mine", [fulfillment, contentment]),
                               ("You can have a place at my side", win, (the_toad, "You can't have done this"))))

rubbish_bins.AddGoal(HaveItemsGoal(rubbish_bins, ("", [discarded_plastic_cup]),
                                   ("", transform_item, (rubbish_bins, discarded_plastic_cup, cup_with_cockroaches, "Afer a moment, a few cockroaches cautiously approach the cup and clamber inside"))))


zoo = Building("Zoo", "Creature Comforts Zoo, fun for the whole family. Come see the animals in their natural* habitats!", zoo_entrance, player)

gift_shop.AddGoal(HaveItemsGoal(player, ("", [gift_shop_stamp_card]),
                                ("", player.AddGoal, (HaveItemsGoal(gift_shop_stamp_card, ("I want to fill out the stamp card", [africa_stamp, polar_stamp, desert_stamp, prairie_stamp, aviary_stamp, aquarium_stamp, herpetarium_stamp]),
                                                                       ("I'll be able to get an awesome gift", gift_shop_clerk.RemoveWontTake, (gift_shop_stamp_card,))),))))
gift_shop.AddGoal(HaveItemsGoal(player, ("", [gift_shop_stamp_card]),
                                ("", player.AddGoal, (HaveItemsGoal(player, ("I want to turn in a completed stamp card at the gift shop", [awesome_gift]),
                                                                    ("I'll have an awesome prize", win, (player, f"Congratulations, you got an awesome prize from the zoo's gift shop"))),))))

zoo.AddPlayerGoal(HaveItemsGoal(player, ("I want to get something to eat at the zoo", [wool_candy, hopcorn]),
                                  ("I can enjoy looking at the animals without being hungry", win, (player, "Congratulations, you enjoyed your day at the zoo! I hope you had a fun time"))))
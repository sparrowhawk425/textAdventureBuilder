from characters.character import Character
from characters.player import Player
from items.item import Item
from rooms.building import Building
from rooms.room import Room

from functions.conversation import converse

class Command:
    def __init__(self, name: str, target=None, action=None) -> None:
        self.__name = name
        self.__target = target
        self.__action = action

    def __repr__(self) -> str:
        return f"{self.__name} {self.__target}"
    
    def GetName(self) -> str:
        return self.__name
    
    def GetTarget(self):
        return self.__target
    
    def GetAction(self):
        return self.__action
    
    def HasAction(self) -> bool:
        return self.__action is not None
    
    def Do(self) -> bool:
        raise NotImplementedError("This is not how we do it")

class MoveCommand(Command):
    def __init__(self, name: str, target, action) -> None:
        super().__init__(name, target, action)

    def Do(self) -> bool:
        self.GetAction()(self.GetTarget())
        return True

class TakeCommand(Command):
    def __init__(self, name: str, target, action, take_from, give_to) -> None:
        super().__init__(name, target, action)
        self.__take_from = take_from
        self.__give_to = give_to

    def Do(self) -> bool:
        item = self.GetTarget()
        if not item.CanTake():
            print(item.CantPickItUp())
        else:
            self.GetAction()(self.__take_from, self.__give_to, self.GetTarget())
        return True
    
class DropCommand(Command):
    def __init__(self, name: str, target, room: Room, character: Character) -> None:
        self.__room = room
        self.__character = character
        super().__init__(name, target)

    def Do(self) -> bool:
        print(f"You {self.GetName()} {self.GetTarget().GetName()}")
        self.__character.RemoveItem(self.GetTarget())
        self.__room.AddItem(self.GetTarget())
        return True

class InventoryCommand(Command):
    def __init__(self, name: str, target) -> None:
        super().__init__(name, target)

    def Do(self) -> bool:
        print(self.GetTarget().GetInventory())
        return True

class LookCommand(Command):
    def __init__(self, name: str, target) -> None:
        super().__init__(name, target)
    
    def Do(self) -> bool:
        print(self.GetTarget().GetDescription())
        return True

class TalkCommand(Command):
    def __init__(self, player: Player, name: str, target, action) -> None:
        self.__player = player
        super().__init__(name, target, action)

    def Do(self) -> bool:
        self.GetAction()(self.__player, self.GetTarget())
        return True
    
class GoalsCommand(Command):

    def Do(self) -> bool:
        for goal in self.GetTarget().GetGoals():
            if not goal.IsComplete():
                print(goal)
        return True
    
class CombineCommand(Command):
    def __init__(self, name: str, target, target2) -> None:
        self.__item2 = target2
        super().__init__(name, target)
    
    def Do(self) -> bool:
        #TODO: how do I setup the combined item options?
        return True

class QuitCommand(Command):

    def Do(self) -> bool:
        print("I guess we're done here!")
        return False

class BadCommand(Command):

    def Do(self) -> bool:
        if self.HasAction():
            self.GetAction()()
        else:
            print("I'm afraid I don't understand")
            print("Do you need some 'help'?")
        return True

class HelpCommand(Command):
    def Do(self) -> bool:
        print("You can perform the following commands:")
        print("'move <room>': Attempt to move to <room>")
        print("'go <room>': Attempt to move to <room>")
        print("'take <item>': Attempt to take <item>")
        print("'drop <item>': Drop an item")
        print("'throw <item>': Throw and drop an item")
        print("'inventory [<character>]': look at character's inventory, or your own")
        print("'look <object>': Get a description of the object")
        print("'talk <character>': Attempt to talk to <character>")
        print("'goals': List the goals to win the game")
        print("'quit'|'exit': End your journey")
        print("'help': Get this message")

        return True

def transfer_item_from_room(room: Room, player: Player, item: Item) -> None:
    '''Helper function to transfer item to player'''
    if room.HasItem(item):
        removed_item = room.RemoveItem(item)
        if isinstance(removed_item, Item):
            player.AddItem(removed_item)
            print(f"You pick up {removed_item.GetName()}")
            return
        print(removed_item)
        return
    print(f"I don't see {item} here")

def parse_command(command: Command, level: Building, player: Player) -> None:
    '''Parse the command string and create the appropriate command'''

    components = command.strip().lower().split(maxsplit=1)
    if len(components) == 0:
        return BadCommand("empty", "empty", lambda: print("Can you speak up? I didn't hear you"))
    name = components[0].lower()
    target = None if len(components) == 1 else components[1]
    room = level.GetCurrentRoom()
    match name:
        case "move" | "go":
            target_room = room.GetNeighbor(target)
            if isinstance(target_room, Room):
                return MoveCommand(name, target_room, level.MoveToRoom)
            return BadCommand(name, target, lambda: print(target_room))
        case "take":
            target_item = room.GetItem(target)
            if target_item is not None:
                return TakeCommand(name, target_item, transfer_item_from_room, room, player)
            if room.HasCharacterByName(target):
                return BadCommand(name, target, lambda:print("You can't take a person!"))
            return BadCommand(name, target, lambda: print(f"I can't find {target} in this room"))
        case "drop" | "throw":
            target_item = player.GetItem(target)
            if target_item is None:
                return BadCommand(name, target, lambda: print(f"You can't drop {target} if you don't have it"))
            return DropCommand(name, target_item, room, player)
        case "inventory":
            if target is None:
                return InventoryCommand(name, player)
            character = room.GetCharacter()
            if character is not None:
                if character.GetName().lower() == target:
                    return InventoryCommand(name, character)
            return BadCommand(name, target, lambda: print(f"Couldn't find inventory of {target}"))
        case "look":
            # Trying to look at the room
            if target is None or room.GetName().lower() == target:
                return LookCommand(name, room)
            # Are they trying to look at the character or one of their items?
            character = room.GetCharacter()
            if character is not None:
                if character.GetName().lower() == target:
                    return LookCommand(name, character)
                thing = character.GetItem(target)
                if isinstance(thing, Item):
                    return LookCommand(name, thing)
            # Are they looking at an item in the room?
            thing = room.GetItem(target)
            if isinstance(thing, Item):
                return LookCommand(name, thing)
            # Are they looking at an item in player inventory?
            thing = player.GetItem(target)
            if isinstance(thing, Item):
                return LookCommand(name, thing)
            return BadCommand(name, target, lambda: print("I don't know what you are trying to look at"))
        case "talk":
            if room.HasCharacterByName(target):
                return TalkCommand(player, name, room.GetCharacter(), converse)
            return BadCommand(name, target, lambda: print(f"Who are you trying to talk to? I don't see {target} here..."))
        case "goals":
            return GoalsCommand(name, player)
        case "help":
            return HelpCommand(name)
        case "quit" | "exit":
            return QuitCommand(name)
        case _:
            return BadCommand(name, target, lambda: print("I'm afraid I don't understand\nDo you need 'help'?"))
        
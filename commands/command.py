from characters.character import Character
from items.item import Item
from rooms.room import Room

from functions.conversation import converse

class Command:
    def __init__(self, name, target=None, action=None):
        self.__name = name
        self.__target = target
        self.__action = action

    def __repr__(self):
        return f"{self.__name} {self.__target}"
    
    def GetName(self):
        return self.__name
    
    def GetTarget(self):
        return self.__target
    
    def GetAction(self):
        return self.__action
    
    def HasAction(self):
        return self.__action is not None
    
    def Do(self):
        raise NotImplementedError("This is not how we do it")

class MoveCommand(Command):
    def __init__(self, name, target, action):
        super().__init__(name, target, action)

    def Do(self):
        try:
            self.GetAction()(self.GetTarget())
        except Exception as e:
            print(e)

class TakeCommand(Command):
    def __init__(self, name, target, action, take_from, give_to):
        super().__init__(name, target, action)
        self.__take_from = take_from
        self.__give_to = give_to

    def Do(self):
        result = self.GetAction()(self.__take_from, self.__give_to, self.GetTarget())

class InventoryCommand(Command):
    def __init__(self, name, target):
        super().__init__(name, target)

    def Do(self):
        print(self.GetTarget().GetInventory())

class LookCommand(Command):
    def __init__(self, name, target):
        super().__init__(name, target)
    
    def Do(self):
        print(self.GetTarget())

class TalkCommand(Command):
    def __init__(self, name, target, action):
        super().__init__(name, target, action)

    def Do(self):
        self.GetAction()(self.GetTarget())
    
class GoalsCommand(Command):

    def Do(self):
        for goal in self.GetTarget().GetGoals():
            if not goal.IsComplete():
                print(goal)
        return True

class QuitCommand(Command):

    def Do(self):
        print("I guess we're done here!")
        exit(0)

class BadCommand(Command):

    def Do(self):
        if self.HasAction():
            self.GetAction()()
        else:
            print("I'm afraid I don't understand")
            print("Do you need some 'help'?")

class HelpCommand(Command):
    def Do(self):
        print("You can perform the following commands:")
        print("'move <room>': Attempt to move to <room>")
        print("'go <room>': Attempt to move to <room>")
        print("'take <item>': Attempt to take <item>")
        print("'inventory': look at your inventory")
        print("'look <object>': Get a description of the object")
        print("'talk <character>': Attempt to talk to <character>")
        print("'goals': List the goals to win the game")
        print("'quit'|'q'|'exit': End your journey")
        print("'help': Get this message")


def transfer_item_from_room(room, player, item):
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

def parse_command(command, level, player):
    '''Parse the command string and create the appropriate command'''

    components = command.split(maxsplit=1)
    name = components[0].lower()
    target = None if len(components) == 1 else components[1].lower()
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
            if room.HasCharacter(target):
                return BadCommand(name, target, lambda:print("You can't take a person!"))
            return BadCommand(name, target, lambda: print(f"I can't find {target} in this room"))
        case "inventory":
            return InventoryCommand(name, player)
        case "look":
            if target is None or room.GetName().lower() == target:
                return LookCommand(name, room)
            character = room.GetCharacter()
            if character is not None and character.GetName().lower() == target:
                return LookCommand(name, character)
            thing = room.GetItem(target)
            if isinstance(thing, Item):
                return LookCommand(name, thing)
            return BadCommand(name, target, lambda: print("I don't know what you are trying to look at"))
        case "talk":
            if room.HasCharacter(target):
                return TalkCommand(name, room.GetCharacter(), converse)
            return TalkCommand(name, target, lambda: print(f"Who are you trying to talk to? I don't see {target} here..."))
        case "goals":
            return GoalsCommand(name, player)
        case "help":
            return HelpCommand(name)
        case "quit" | "q" | "exit":
            return QuitCommand(name)
        case _:
            return BadCommand(name, target, lambda: print("I'm afraid I don't understand\nDo you need 'help'?"))
        
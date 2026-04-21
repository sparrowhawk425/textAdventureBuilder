from characters.character import Character
from characters.player import Player
from functions.goals import give_item

class Command:
    def __init__(self, player: Player, name: str, target=None, action=None):
        self.__player = player
        self.__name = name
        self.__target = target
        self.__action = action

    def __repr__(self) -> str:
        return f"{self.__name} {self.__target}"
    
    def GetPlayer(self) -> Player:
        return self.__player
    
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

class TakeFromCharacterCommand(Command):

    def __init__(self, player: Player, name: str, target, character: Character) -> None:
        super().__init__(player, name, target)
        self.__character = character

    def Do(self) -> bool:
        item = self.GetTarget()
        print(f"You try to take {item.GetName()} from {self.__character.GetName()}")
        if item.CanTake():
            give_item(self.__character, self.GetPlayer(), item)
        else:
            print(f"{self.__character.GetName()} wants to keep {item.GetName()}")
        return True

class GiveToCharacterCommand(Command):
    def __init__(self, player: Player, name: str, target, character: Character) -> None:
        super().__init__(player, name, target)
        self.__character = character
    
    def Do(self) -> bool:
        item = self.GetTarget()
        if not self.__character.WontTake(item):
            give_item(self.GetPlayer(), self.__character, item)
        else:
            print(f"{self.__character.GetName()} doesn't want {item.GetName()}")
        return True

class InventoryCommand(Command):

    def __init__(self, player: Player, name: str, target) -> None:
        super().__init__(player, name, target)
    
    def Do(self) -> bool:
        print(self.GetTarget().GetInventory())
        return True
    
class GoalsCommand(Command):

    def Do(self) -> bool:
        have_goals = False
        for goal in self.GetTarget().GetGoals():
            if not goal.IsComplete():
                have_goals = True
                print(goal)
        if not have_goals:
            print("They have no particular ambitions. At the moment")
        return True
    
class SecretWordCommand(Command):

    def __init__(self, player: Player, name: str, character) -> None:
        self.__character = character
        super().__init__(player, name)

    def Do(self) -> bool:
        self.__character.PerformSecretAction()
        return True

class EndConversationCommand(Command):

    def Do(self) -> bool:
        print(f"You end the conversation with {self.GetTarget().GetName()}")
        return False
    
class BadTalkingCommand(Command):
    def Do(self) -> bool:
        if self.HasAction():
            self.GetAction()()
        else:
            print("They didn't understand you.")
            print("Do you need some 'help'?")
        return True

class HelpCommand(Command):
    def Do(self) -> bool:
        print("You can perform the following commands:")
        print("'take <item>': Attempt to take <item>")
        print("'give <item>': Give item to character")
        print("'inventory [<character>]': if provided, look at character's inventory, otherwise look at your own")
        print("'goals': Learn the goals of the character")
        print("'end': End the conversation")
        print("'help': Get this message")
        return True


def parse_command(player: Player, command: Command, character: Character) -> None:
    components = command.strip().lower().split(maxsplit=1)
    name = components[0]
    target = None if len(components) == 1 else components[1]
    match name:
        case "take":
            item_name = target
            if item_name is None:
                return BadTalkingCommand(player, name, action=lambda: print("What are you trying to take?"))
            if character.HasItemByName(item_name):
                return TakeFromCharacterCommand(player, name, character.GetItem(item_name), character)
            else:
                return BadTalkingCommand(player, name, action=lambda: print(f"{character.GetName()} doesn't have {item_name}"))
        case "give":
            item_name = target
            if item_name is None:
                return BadTalkingCommand(player, name, action=lambda: print("What are you trying to give away?"))
            if player.HasItemByName(item_name):
                return GiveToCharacterCommand(player, name, player.GetItem(item_name), character)
            else:
                return BadTalkingCommand(player, name, action=lambda: print(f"You don't have any {item_name} to give away"))
        case "inventory":
            if target is None:
                return InventoryCommand(player, name, player)
            elif target == character.GetName().lower():
                return InventoryCommand(player, name, character)
            return BadTalkingCommand(player, name, action=lambda: print(f"You can't see the inventory of {target}. They aren't here"))
        case "goals":
            return GoalsCommand(player, name, character)
        case "end":
            return EndConversationCommand(player, name, character)
        case "help":
            return HelpCommand(player, name)
        case _:
            if character.HasSecretWord() and name.lower() == character.GetSecretWord():
                return SecretWordCommand(player, name, character)
            return BadTalkingCommand(player, name)

def converse(player: Player, character: Character):
    while True:
        print(character.GetDescription())
        character.Talk()
        command_string = input("\nWhat do you wish to talk about? > ")
        command = parse_command(player, command_string, character)
        if not command.Do():
            break
        character.CheckGoals()

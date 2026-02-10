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
    def __init__(self, name, target, action):
        super().__init__(name, target, action)

    def Do(self):
        print("You can't pick that up")

class TalkCommand(Command):
    def __init__(self, name, target, action):
        super().__init__(name, target, action)

    def Do(self):
        self.GetAction()()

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
        print("'talk <character>': Attempt to talk to <character>")
        print("'quit'/'q': End your journey")
        print("'help': Get this message")

def parse_command(command, level, player):
    '''Parse the command string and create the appropriate command'''

    components = command.split(maxsplit=1)
    name = components[0].lower()
    target = None if len(components) == 1 else components[1].lower()
    room = level.GetCurrentRoom()
    match name:
        case "move" | "go":
            try:
                return MoveCommand(name, room.GetNeighbor(target), level.MoveToRoom)
            except ValueError as e:
                def wrap_error():
                    nonlocal e
                    print(e) # TODO: This blows up because it doesn't know the correct scope or something...
                return BadCommand(name, target, wrap_error)
        case "take":
            return TakeCommand(name, target, room.RemoveItem) #TODO: How do I move the object from the room to the player?
        case "talk":
            if room.HasCharacter():
                return TalkCommand(name, target, room.GetCharacter().Talk)
            return TalkCommand(name, target, lambda: print("Who are you trying to talk to? There's no one here..."))
        case "help":
            return HelpCommand(name)
        case "quit" | "q":
            return QuitCommand(name)
        case _:
            return BadCommand(name, target)
        
from characters.character import Character

class Player(Character):
    def __init__(self, name, description, items=[], talk_lines=[]):
        self.__has_won = False
        self.__has_lost = False
        super().__init__(name, description, items, talk_lines)

    def HasWon(self):
        return self.__has_won
    
    def SetHasWon(self, has_won):
        self.__has_won = has_won

    def HasLost(self):
        return self.__has_lost
    
    def SetHasLost(self, has_lost):
        self.__has_lost = has_lost

    def Clear(self):
        self.GetInventory().Clear()
        self.GetGoals().clear()
        self.__has_won = False
        self.__has_lost = False

player = Player("Nobody", "The player of this game")

def win(player, congrats_line):
    print(congrats_line)
    player.SetHasWon(True)

def lose(player, failure_line):
    print(failure_line)
    player.SetHasLost(True)
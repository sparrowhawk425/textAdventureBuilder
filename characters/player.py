from characters.character import Character

player = Character("Nobody", "The player of this game")

def win(player):
    print(f"Congratulations {player.GetName()}! You won!")
    exit(0)
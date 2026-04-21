from functions.loop import level_select
from functions.loop import game_loop

from characters.player import Player

def main():
    print("You can 'quit' at any time")
    name = input("What is your name? > ")
    
    player = Player("Nobody", "The player of this game")
    player.SetName(name)
    
    while True:
        # Select level to play
        level = level_select(player)
        # Perform main game loop
        player.Clear()
        level.Clear()
        level.SetPlayerGoals(player)
        game_loop(player, level)


if __name__ == "__main__":
    main()

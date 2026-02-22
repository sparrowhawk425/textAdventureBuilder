from functions.loop import level_select
from functions.loop import game_loop

from characters.player import player

def main():
    print("You can 'quit' at any time")
    name = input("What is your name? > ")
    
    while True:
        # Select level to play
        level = level_select(name)
        # Perform main game loop
        player.SetName(name)
        player.Clear()
        level.Clear()
        level.SetPlayerGoals(player)
        game_loop(player, level)


if __name__ == "__main__":
    main()

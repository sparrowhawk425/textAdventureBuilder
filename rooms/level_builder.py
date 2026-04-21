from rooms.building import Building
from rooms.room import Room, Door
from characters.character import Character
from characters.goal import Goal
from characters.player import Player
from items.item import Item
from commands.command import Command

class LevelBuilder:
    def __init__(self, name: str, description: str, player: Player, commands: list[Command] = []):
        self.__name = name
        self.__desc = description
        self.__player = player
        self.__commands = commands
        self.__items = {}
        self.__characters = {}
        self.__rooms = {}

    def build_level(self, starting_room_name: str) -> Building:
        return Building(self.__name, self.__desc, self.__rooms[starting_room_name], self.__player, self.__commands)

    def add_room(self, room: Room) -> None:
        self.__rooms[room.GetName()] = room

    def add_item(self, item: Item) -> None:
        self.__items[item.GetName()] = item
    
    def add_character(self, character: Character) -> None:
        self.__characters[character.GetName()] = character

    def get_room(self, room_name: str) -> Room:
        return self.__rooms[room_name]
    
    def get_character(self, character_name: str) -> Character:
        return self.__characters[character_name]
    
    def get_item(self, item_name: str) -> Item:
        return self.__items[item_name]
    
    def get_items(self, item_names: list[str]) -> list[Item]:
        return list(map(lambda name: self.__items[name], item_names))

    def add_item_to_room(self, room_name: str, item_name: str) -> None:
        self.__rooms[room_name].AddItem(self.__items[item_name])

    def add_items_to_room(self, room_name: str, item_names: list[str]) -> None:
        for item_name in item_names:
            self.add_item_to_room(room_name, item_name)

    def add_character_to_room(self, room_name: str, character_name: str) -> None:
        self.__rooms[room_name].AddCharacter(self.__characters[character_name])

    def add_item_to_character(self, character_name: str, item_name: str) -> None:
        self.__characters[character_name].AddItem(self.__items[item_name])

    def add_items_to_character(self, character_name: str, item_names: list[str]) -> None:
        for item_name in item_names:
            self.add_item_to_character(character_name, item_name)

    def connect_rooms(self, from_room_name: str, to_room_name: str, door: Door) -> None:
        self.__rooms[from_room_name].AddNeighbor(self.__rooms[to_room_name], door)

    def connect_all_rooms(self, from_room_name: str, neighbors: list[str]) -> None:
        for neighbor in neighbors:
            self.connect_rooms(from_room_name, neighbor, Door(self.__rooms[from_room_name], self.__rooms[neighbor]))

    def add_player_goal(self, goal: Goal) -> None:
        self.__player.AddGoal(goal)
    
    def add_character_goal(self, character_name: str, goal: Goal) -> None:
        self.__characters[character_name].AddGoal(goal)

    def add_room_goal(self, room_name: str, goal: Goal) -> None:
        self.__rooms[room_name].AddGoal(goal)

# Goal utility functions

def give_item(from_char, to_char, item):
    '''Transfer an item from one character to another character'''
    print(f"{from_char.GetName()} gives {item.GetName()} to {to_char.GetName()}")
    from_char.RemoveItem(item)
    item.SetCanTake(True)
    to_char.AddItem(item)

def give_items(from_char, to_char, items):
    '''Transfer multiple items from one character to another character'''
    for item in items:
        give_item(from_char, to_char, item)

def add_item(actor, item, container, owner):
    '''Add an item to a container item'''
    print(f"{actor.GetName()} adds {item.GetName()} to {container.GetName()}")
    container.AddItem(item)
    give_item(actor, owner, container)
    actor.AddWontTake(container)
    
def transform_item(owner, old_item, new_item, description):
    '''Transform an item'''
    print(description)
    owner.RemoveItem(old_item)
    owner.AddItem(new_item)
    new_item.SetCanTake(True)

def transform_items(owner, old_items, new_item, description):
    '''Transform a set of items into something new'''
    print(description)
    for item in old_items:
        owner.RemoveItem(item)
    owner.AddItem(new_item)
    new_item.SetCanTake(True)

def give_updated_item(from_obj, to_obj, old_item, new_item, description):
    '''Transform and give an item to a character'''
    transform_item(from_obj, old_item, new_item, description)
    give_item(from_obj, to_obj, new_item)

def update_door(room1, room2, key, locked_str):
    door = room1.GetDoor(room2)
    door.AddKey(key)
    door.SetLockedStr(locked_str)

def unlock_door(room1, room2):
    door = room1.GetDoor(room2)
    door.SetIsLocked(False)

def remove_character(room, character, description):
    print(description)
    if room.HasCharacter(character):
        room.RemoveCharacter(character)

def replace_goal(room, old_goal, new_goal, description):
    print(description)
    room.RemoveGoal(old_goal)
    room.AddGoal(new_goal)
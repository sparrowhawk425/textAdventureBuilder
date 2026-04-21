# Text Adventure Engine

A simple text adventure engine built in Python designed to be flexible and extensible. The control scheme is fairly rudimentary, but simple to use and extend. It uses a set of one word commands to dictate the actions of the character. Additional targets can be included in the command to specify how to perform the command.

## Commands

As an example, you can use `go parlor` to move the player to the parlor, or `talk inky` to enter a dialog loop with a character named Inky. It's set up to be fairly easy to add new commands to extend the capabilities of the program.

## Designing Levels

Creating the levels is also extendable. I am currently storing levels in their own directory, with each file defining the features for a single level. You can then include the new level in a list used by the main game loop. I start by creating the items used in the level, then add the characters in the rooms and finally define the rooms themselves. As you build out the rooms, you can include the items and characters they hold and their list of neighbors, which is how it builds out the graph. The level itself only knows about the starting room. The game loop only operates on the player's current room.

By default, doors between rooms are unlocked, but it's possible to add a neighboring room with a locked door, along with its key and custom descriptions. I thought about having a separate 'key' type, but ultimately it seemed unnecessary and more flexible to permit any regular item to be used as a key.

The other big feature is to define goals. You can create goals for characters, including the player, to change the gamestate in some manner. The main goal I've utilized is a trading system, by which the player gives a character a set of items and the character gives another item in exchange. But the goal system is designed to be extremely flexible. The base Goal class checks a list of predicates to see if all the requirements have been met and you can define your own predicates to create any kind of goal. Once the predicates are all met, the goal's reward will execute. The reward is similarly flexible and can be defined by any function. It can be used to give an item to the player, or to reveal hidden rooms or items, or anything you choose. I additionally added goals to the rooms, to be used as triggers. When a player is in a room and the conditions of the room's goals are met, the reward will trigger.

I've created a level builder class to store the level information as you build it out, but I'm not sure how useful it really is. I've built one map (Baronial Manor) using the level builder as an example, but I've left the more complex level (Zoo) as a single function that builds the entire level. The structures of the two are similar, but I will see what features can be added to the level builder to make it more valuable to use.

## Future Enhancements

Make the Command parsing more customizable. As part of the level-builder, make the list of available commands customizable per-level. That way, levels with more features won't necessarily bloat the commands (that aren't useful) in simpler levels.
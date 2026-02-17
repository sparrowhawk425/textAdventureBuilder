from functools import reduce

from characters.character import Character

class Goal:
    '''
    A Goal has a list of predicates that when all are true activate the reward.

    The base class includes a predicate tuple which contains a text description of the goal and a list of predicates to meet the goal.
    The reward tuple similarly has a reward description and a reward function to call, along with its args.
    '''

    def __init__(self, owner, predicates_tup, reward_tup):
        self.__owner = owner
        self.__predicate_description = predicates_tup[0]
        self.__predicates = predicates_tup[1]
        self.__reward_description = reward_tup[0]
        self.__reward = reward_tup[1]
        self.__reward_args = reward_tup[2]
        self.__reward_given = False

    def __repr__(self):
        return f"{self.__owner.GetName()}: Well, {self.__predicate_description}\n{self.__owner.GetName()}: Then, {self.__reward_description}"
    
    def GetOwner(self):
        return self.__owner
    
    def IsComplete(self):
        if len(self.__predicates) == 0:
            return False
        for pred in self.__predicates:
            if not pred():
                return False
        return True
    
    def Check(self):
        if self.IsComplete() and not self.__reward_given:
            if isinstance(self.__owner, Character):
                print(f"{self.__owner.GetName()}: Thank you kindly")
            self.__reward(*self.__reward_args)
            self.__reward_given = True

class HaveItemsGoal(Goal):
    '''A Goal that takes a list of items and builds a list of predicates checking if the owner possesses every item.'''

    def __init__(self, owner, items_tup, reward_tup):
        self.__items = items_tup[1]
        predicates_tup = (items_tup[0], list(map(lambda i: build_predicate(owner.HasItem, i), self.__items)))
        super().__init__(owner, predicates_tup, reward_tup)

    def Check(self):
        for item in self.__items:
            if self.GetOwner().HasItem(item):
                item.SetCanTake(False)
        return super().Check()

class MissingItemsGoal(Goal):
    '''A Goal that takes a list of items and builds a list of predicates checking if the owner does not possess any item.'''

    def __init__(self, owner, items_tup, reward_tup):
        self.__items = items_tup[1]
        predicates_tup = (items_tup[0], list(map(lambda i: build_not_predicate(owner.HasItem, i), self.__items)))
        super().__init__(owner, predicates_tup, reward_tup)

def build_predicate(obj_func, *args):
    def pred():
        return obj_func(*args)
    return pred

def build_not_predicate(obj_func, *args):
    def pred():
        return not obj_func(*args)
    return pred
from functools import reduce

class Goal:
    '''A Goal has a list of predicates that when all are true activate the reward'''

    def __init__(self, predicates_tup, reward_tup, params):
        self.__predicate_descriptions = list(map(lambda p: p[0], predicates_tup))
        self.__predicates = list(map(lambda p: p[1], predicates_tup))
        self.__reward_description = reward_tup[0]
        self.__reward = reward_tup[1]
        self.__reward_params = params
        self.__reward_given = False

    def __repr__(self):
        return f"Well, {',\n'.join(self.__predicate_descriptions)}\nThen, {self.__reward_description}"
    
    def IsComplete(self):
        for pred in self.__predicates:
            print(pred)
            if (not pred):
                print("Predicate not satisfied")
                return False
        print("All predicates satisfied")
        return True
    
    def Check(self):
        if self.IsComplete() and not self.__reward_given:
            print("Thank you so much")
            self.__reward(*self.__reward_params)
            self.__reward_given = True

# TODO: This doesn't work. The predicate always seems to be returning true
def build_predicate(obj_func, value):
    def pred():
        print(f"Does {obj_func}() == {value}")
        return obj_func() == value
    return pred
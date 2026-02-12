from functools import reduce

class Goal:
    '''A Goal has a list of predicates that when all are true activate the reward'''

    def __init__(self, owner, predicates_tup, reward_tup, params):
        self.__owner = owner
        self.__predicate_descriptions = list(map(lambda p: p[0], predicates_tup))
        self.__predicates = list(map(lambda p: p[1], predicates_tup))
        self.__reward_description = reward_tup[0]
        self.__reward = reward_tup[1]
        self.__reward_params = params
        self.__reward_given = False

    def __repr__(self):
        return f"{self.__owner.GetName()}: Well, {',\n\t'.join(self.__predicate_descriptions)}\n{self.__owner.GetName()}: Then, {self.__reward_description}"
    
    def IsComplete(self):
        if len(self.__predicates) == 0:
            return False
        for pred in self.__predicates:
            if not pred():
                return False
        return True
    
    def Check(self):
        if self.IsComplete() and not self.__reward_given:
            print(f"{self.__owner.GetName()}: Thank you kindly")
            self.__reward(*self.__reward_params)
            self.__reward_given = True

def build_predicate(obj_func, value):
    def pred():
        return obj_func(value)
    return pred
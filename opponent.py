import random
from typing import Union

class Opponent:

    def __init__(self):
        pass

    def take_decision(self)->Union[int, bool]:
        decision = random.randint(1,2)
        return decision
    

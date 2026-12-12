try:
    import random
    from typing import Iterable, Optional, Tuple
    from deck import Deck
    import sys
    import time
except ModuleNotFoundError as mnfe:
    print(mnfe)
    sys.exit(1)


class Dealer:
    def __init__(self, auto_reshuffle: bool = False):
        self.auto_reshuffle = auto_reshuffle # reshufle the deck of cards
        self.reshuffle_count = 0
        self.deck: dict[str, list[str]] = {} # deck dictionary
        self.card_types: list[str] = [name for name in self.deck.keys()] # card types list

    # Using Fisher-Yates Shuffle Algorithm to shuffle the deck
    @staticmethod
    def shuffler(arr, length)->Iterable:
        for i in range(length-1, 0, -1):
            j = random.randint(0,i)
            arr[i], arr[j] = arr[j], arr[i]
        return arr

    # In case that the deck be empty
    def reset_deck(self):
        self.deck = Deck

    def shuffle_deck(self, reshuffle:Optional[bool] = None)->None:
    
        # Using dict comperhession to create a shuffled deck
        self.deck = {
            suit : self.shuffler([card for card in cards], len(cards)) for
            suit, cards in zip(self.deck.keys(), self.deck.values())
        }
        self.reshuffle_count += 1 # Increase the counting
        
    # Track the state of the deck
    def is_deck_empty(self)->bool:
        self.deck_empty = False
        return self.deck_empty

    # Determinate the card value
    def card_value(self, card_name:str)->int:
        name = card_name.split("_")[0]

        if name in ("jack", "king", "jack", "queen"):
            return 10
        if name in ("ace"):
            return 11
        return int(name)

    # Assing a card method
    def assign_card(self)->Iterable:
        cp= ""
        random_card:str = random.choice([suit for suit in self.deck.keys()]) # suit e.g hearts
        random_value:int = random.choice([val for val in self.deck[random_card]])
        cp = random_value # name of the card  e.g 4_of_spades
        random_value = self.card_value(random_value) # Value e.g 4
        self.deck[random_card].remove(cp)
        return ((random_card, cp), random_value)

    def remaining_cards(self, d:dict):
        cards = set([card for list_cards in
                                d.values() for card in list_cards])
                
        return len(cards)
    

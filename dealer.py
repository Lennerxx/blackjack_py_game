try:
    import random
    from typing import Iterable, Optional, Tuple
    from deck import Deck
    import sys
except ModuleNotFoundError as mnfe:
    print(mnfe)
    sys.exit(1)


class Dealer:
    def __init__(self, auto_reshuffle: bool = False):
        self.auto_reshuffle = auto_reshuffle # reshufle the deck of cards
        self.reshuffle_count = 0
        self.deck: dict[str, list[str]] = {} # deck dictionary
        self.card_types: list[str] = [name for name in self.deck.keys()] # card types list
        #self.reset_deck() # deck reset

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
        # No matter for now
        excluded_cards = set([card for list_cards in
                               self.deck.values() for card in list_cards])
        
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
    def card_values(self, card_name:str)->int:
        name = card_name.split("_")[0]

        if name in ("jack", "king", "jack", "queen"):
            return 10
        if name in ("ace"):
            return 11
        return int(name)


if __name__ == "__main__":
    dealer = Dealer()
    dealer.deck = Deck
    print("Deck before shuffling:")
    for key, value in dealer.deck.items():
        print(f"{key}: {value}\n")
    print("\n")
    dealer.shuffler_deck()
    print("Deck after shuffling:")
    for key, value in dealer.deck.items():
            print(f"{key}: {value}\n")
    
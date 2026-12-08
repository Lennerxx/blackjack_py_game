import random
from typing import Iterable, Optional, Tuple
from deck import Deck


class Dealer:
    def __init__(self, auto_reshuffle: bool = False):
        self.auto_reshuffle = auto_reshuffle
        self.reshuffle_count = 0
        self.deck: dict[str, list[str]] = {} # deck dictionary
        self.cTypes: list[str] = [] # card types list
        self.reset_deck() # deck reset method

    def reset_deck(self, exclude_cards: Optional[Iterable[str]] = None) -> None:
        """Reset the deck to a fresh copy of Deck, optionally excluding cards currently in play."""
        excluded = set(exclude_cards) if exclude_cards else set()
        self.deck = {
            suit: [card for card in cards if card not in excluded]
            for suit, cards in Deck.items()
        }
        # Card types
        self.cTypes = [suit for suit, cards in self.deck.items() if cards]

    # Get card value by its name
    def card_value(self, card: str) -> int:
        rank = card.split("_")[0]
        if rank in ("jack", "queen", "king"):
            return 10
        if rank == "ace":
            return 11
        return int(rank)

    def remove_card(self, card_type: str, card: str) -> None:
        self.deck[card_type].remove(card)
        # If not cards remaining from a type remove the card type from cTypes
        if not self.deck[card_type] and card_type in self.cTypes:
            self.cTypes.remove(card_type)

    def remaining_cards(self) -> int:
        return sum(len(cards) for cards in self.deck.values())

    def is_deck_empty(self) -> bool:
        return not self.cTypes

    def assign_card(
        self, exclude_cards: Optional[Iterable[str]] = None
    ) -> Optional[Tuple[str, str]]:
        """Deal a random (suit, card) tuple and remove it from the deck.

        If all cards have been dealt:
        - When auto_reshuffle is True, resets the deck (excluding any cards in play) and deals.
        - When auto_reshuffle is False, returns None.
        """
        if self.is_deck_empty():
            if not self.auto_reshuffle:
                return None
            self.reset_deck(exclude_cards=exclude_cards)
            self.reshuffle_count += 1
            if self.is_deck_empty():
                return None

        weights = [len(self.deck[suit]) for suit in self.cTypes]
        card_type = random.choices(self.cTypes, weights=weights, k=1)[0]
        card = random.choice(self.deck[card_type])
        self.remove_card(card_type, card)
        return card_type, card


"""
if __name__ == "__main__":
    dealer = Dealer(auto_reshuffle=False)
    dealt_count = 0

    while not dealer.is_deck_empty():
        result = dealer.assign_card()
        if result is None:
            break
        suit, card = result
        dealt_count += 1
        print(f"{dealt_count:2d}. {suit}: {card} (value={dealer.card_value(card)}, left={dealer.remaining_cards()})")

    print(f"\nAll {dealt_count} cards delivered. Deck empty: {dealer.is_deck_empty()}")
    print("Attempting to deal from empty deck (auto_reshuffle=False):", dealer.assign_card())

    dealer.reset_deck()
    print(f"After reset_deck(): {dealer.remaining_cards()} cards available.")
"""
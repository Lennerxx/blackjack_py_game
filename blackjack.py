try:
    from enum import Enum, auto
    import sys
    from typing import Iterable
except ModuleNotFoundError as mnfe:
    print(mnfe)
    sys.exit(1)

def hand_total(hand:list[int]) -> int: # resolves the hand with aces
    total = sum(hand)
    aces = hand.count(11)
    while total > 21 and aces: # sum of hand > 21 and there is an ace
        total -= 10
        aces -= 1
    return total


# Resolution func called once every round
def resolve_round(player_hand:list[int], dealer_hand:list[int], bet:int):
    p, d = hand_total(player_hand), hand_total(dealer_hand)
    player_blackjack = (len(player_hand) == 2 and p == 21)
    dealer_blackjack = (len(dealer_hand) == 2 and d == 21)

    if player_blackjack and not dealer_blackjack:
        return "YOU BLACKJACK", int(bet * 2.5)
    if not player_blackjack and dealer_blackjack:
        return "DEALER BLACKJACK", 0
    if player_blackjack and dealer_blackjack:
        return "BOTH BLACKJACK", int(bet)
    if p > 21:
        return "BUST", 0
    if d > 21 or p > d:
        return "YOU_WON", bet * 2
    if p == d:
        return "PUSH", bet
    return "LOSE", 0

class Phase(Enum):
    BETTING = auto()# Choose chips to set a bet
    PLAYER_TURN = auto() # Choose hit, stand, split or double
    DEALER_TURN = auto() # Reveal the entire hand
    ROUND_OVER = auto() # Update player bank, deck and show banners



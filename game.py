try:
    from opponent import Opponent
    from player import Player
    from dealer import Dealer
    from typing import Optional, Union
except ModuleNotFoundError as mnf:
    print(mnf)
    exit(1)


"""Player decisions: 

-Hit: Take another card

-stand: Take no more cards

-Double down: increase the intial bet by 100% and take exactly one more card

-Split: Create two hands from a starting hand where
both cards are the same value.

-Surrender: forfeit half the bet and the hand immediately

"""


"""
Opponent constraints:

-Never surrender
-Never doubles 
-Never splits
"""


def main():
    dealer =  Dealer(auto_reshuffle=False)
    human = Player()
    pc = Opponent()

    deck = dealer.deck
    

    # Hands of cards
    human_hand:list[int] = []
    pc_hand:list[int] = []
    
    """Initial money to bet"""
    playerMoney:int = 1000 
    opponentMoney:int = 1000

    controlVar1:bool = True

    while controlVar1 or playerMoney or opponentMoney:
        print("hearts remaining: ",len(deck["hearts"]))
        print("spades remaining: ",len(deck["spades"]))
        print("diamonds remaining: ",len(deck["diamonds"]))
        print("clubs remaining: ",len(deck["clubs"]))
        print("\n---------")
        print("NEW ROUND")
        print("---------\n")
        
        """Player sets the initial bet"""
        playerInitialBet:int = 0
        while True:
            playerInitialBet = human.set_bet(playerMoney)
            if playerInitialBet:
                #playerMoney -= playerInitialBet
                break

        """Distribute the first two card to each player and opponent"""
        for i in range(2):
            print("\n")
            chosen_card = dealer.assign_card()
            if not chosen_card:
                print("Empty deck.\n")
                return
            card1:int = dealer.card_value(chosen_card[1])
            if 11 in human_hand and card1 == 11:
                human_hand.append(1)
                print(f"You have received: {chosen_card[1]}")
            human_hand.append(card1)
            print(f"You have received: {chosen_card[1]}")

            chosen_card = dealer.assign_card()
            if not chosen_card:
                print("Empty deck.\n")
                return
            card2:int = dealer.card_value(chosen_card[1])
            if 11 in pc_hand and card2 == 1:
                pc_hand.append(1)
                if i == 1:
                    pass
                else:
                    print(f"Opponent has received: {chosen_card[1]}")
            pc_hand.append(card2)
            if i == 0:
                pass
            else:
                print(f"Opponent has received: {chosen_card[1]}")
                print("\n")

            """Checking hands after first two cards"""
            
            #Draw by blackjacks
            if sum(human_hand) == 21 and sum(pc_hand) == 21:
                print("\nPush! Blackjack for both of you.\n")
                controlVar1 = False
            #Player wins by blackjack
            elif sum(human_hand) == 21 and sum(pc_hand) < 21:
                print(f"\nYou won by blackjack!\n")
                playerMoney += playerInitialBet + 100 # Opponent will always bets $100
                print(f"Value of your hand: {sum(human_hand)}")
                print(f"Value of the opponent's hand: {sum(pc_hand)}")
                print(f"Your gains $100")
                print(f"Opponent loses $100\n")
                controlVar1 = False
            # Opponent wins by blackack
            elif sum(pc_hand) == 21 and sum(human_hand) < 21:
                print(f"\nOpponent wins by blackjack!\n")
                opponentMoney += playerMoney
                playerMoney -= playerInitialBet  
                print(f"\nOpponent wins by blackjack!\n")
                print(f"Value of your hand: {sum(human_hand)}")
                print(f"Value of the opponent's hand: {sum(pc_hand)}")
                print(f"You lose ${playerInitialBet}")
                print(f"Opponent gains ${playerInitialBet}\n")
                controlVar1 = False

        if not controlVar1:
            controlVar1 =  True # Restart the mainloop
            human_hand = []
            pc_hand = []
            continue
        
        controlVar2:bool = True
        # Playing taking decisions(rounds)
        while controlVar2:

            print("\nYour turn")
            print("---------\n")
            # User decision section
            controlVar3 = True
            while controlVar3:
                
                user_decision:Union[int, bool] = human.take_decision()
                while not user_decision:
                    if user_decision:
                        break
                    user_decision = human.take_decision()

                # Hit
                if user_decision == 1:
                    new_card = dealer.assign_card()
                    if not new_card:
                        print("Empty deck.\n")
                        return
                    card_value = dealer.card_value(new_card[1])
                    if sum(human_hand) > 10 and card_value == 11:
                        human_hand.append(1)
                        print(f"\nYou have received {new_card[1]}\n")
                
                    else:
                        human_hand.append(card_value)
                        print(f"\nYou have received {new_card[1]}\n")
                    
                # Stand
                if user_decision == 2:
                    break

                # Double down
                if user_decision == 3:
                    print("")
                    playerInitialBet = playerInitialBet * 2
                    new_card = dealer.assign_card()
                    card_value = dealer.card_value(new_card[1])
                    if sum(human_hand) > 10 and card_value == 11:
                        human_hand.append(1)
                        print(f"\nYou have received {new_card[1]}\n")
                
                    else:
                        human_hand.append(card_value)
                        print(f"\nYou have received {new_card[1]}\n")

                # Surrender
                if user_decision == 4:
                    playerInitialBet = playerInitialBet // 2
                    opponentMoney += playerInitialBet
                    playerMoney -= playerInitialBet
                    print("You lose the half of your bet and your entire hand.")
                    print(f"Money deducted from your bet: ${playerInitialBet}")
                    print(f"Opponent gains ${playerInitialBet}")
                    controlVar2 = False
                    break

                if sum(human_hand) > 21:
                    opponentMoney += playerInitialBet
                    playerMoney -= playerInitialBet
                    print("You were busted!")
                    print(f"Value of your hand: {sum(human_hand)}")
                    print(f"You lose ${playerInitialBet}")
                    print(f"Opponent gains ${playerInitialBet}")
                    controlVar2 = False
                    break

            if not controlVar2:
                print("\n\n")
                print(f"---Player money: ${playerMoney}---")
                print(f"---Opponent money: ${opponentMoney}---")
                print("\n\n")

                # Reset the hands
                human_hand = []
                pc_hand = []
                break
            
            # Opponent decision section
            print("\nOpponent's turn")
            print("-------------\n")
            controlVar4 = True
            while controlVar4:

                opponent_decision:int[Optional[bool]] = pc.take_decision()
                if opponent_decision == 1:
                    # Hit
                    print("\nOpponent has chosen hit\n")
                    new_card = dealer.assign_card()
                    if not new_card:
                        print("Empty deck.\n")
                        return
                    card_value = dealer.card_value(new_card[1])
                    if sum(pc_hand) > 10 and card_value == 11:
                        pc_hand.append(1)
                        print(f"\nOpponent has received {new_card[1]}\n")

                    else:
                        pc_hand.append(card_value)
                        print(f"\nOpponent has received {new_card[1]}\n")

                if sum(pc_hand) > 21:
                    playerMoney += 100 
                    opponentMoney -= 100
                    print("You won!")
                    print(f"Value of your hand: {sum(human_hand)}")
                    print(f"You gain $100")
                    print(f"Opponent loses $100")
                    controlVar2 =  False
                    break
                # Stand
                if opponent_decision == 2:
                    print("\nOpponent has chosen stand\n")
                    break


            if not controlVar2:
                print("\n\n")
                print(f"---Player money: ${playerMoney}---")
                print(f"---Opponent money: ${opponentMoney}---")
                print("\n\n")

                # Reset the hands
                human_hand = []
                pc_hand = []
                break

            """DRAW"""
            if (sum(human_hand) == sum(pc_hand)) and (sum(human_hand) <= 21 and sum(pc_hand) <= 21) :
                print("\nDraw!")
                print(f"Value of your hand: {human_hand}")
                print(f"Value of the opponents hand: {pc_hand}")
                print("\n")
                controlVar2 =  False
                break

            """Human wins by a greater hand value"""
            if sum(human_hand) > sum(pc_hand) and sum(human_hand) <= 21:
                playerMoney += 100 
                opponentMoney -= 100
                print("You won!")
                print(f"Value of your hand: ${sum(human_hand)}")
                print(f"Value of the opponent's hand: {sum(pc_hand)}")
                print(f"Your gains $100")
                print(f"Opponent loses $100")
                controlVar2 =  False

            """Opponent wins by a greater hand value"""
            if sum(pc_hand) > sum(human_hand) and sum(pc_hand) <= 21:
                opponentMoney += playerInitialBet
                playerMoney -= playerInitialBet
                print("You were busted!")
                print(f"Value of your hand: {sum(human_hand)}")
                print(f"Value of the opponent's hand: {sum(pc_hand)}")
                print(f"You lose ${playerInitialBet}")
                print(f"Opponent gains ${playerInitialBet}")
                controlVar2 =  False

            if not controlVar2:
                print("\n\n")
                print(f"---Player money: ${playerMoney}---")
                print(f"---Opponent money: ${opponentMoney}---")
                print("\n\n")

                # Reset the hands
                human_hand = []
                pc_hand = []
                break
                    

if __name__ == "__main__":
    main()

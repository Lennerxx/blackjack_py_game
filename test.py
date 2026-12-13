try:
    import pygame as pg
    import sys
    from mobilecard import MobileCard
    from loadImage import load_img
    from pathlib import Path
    from typing import Iterable, Optional, Union
    from buttons import(
        DealButton,
        StandButton,
        SplitButton,
        HitButton,
        ResetButton
    )
    import setproctitle
    from tkinter import messagebox
    from chips import (
        Chip,
        select_chip,
        PressedChip
        )
    from dealer import Dealer
    from player import Player
    from opponent import Opponent
    from deck import Deck
    from tkinter import messagebox
    from band_images import(
        blackjack,
        push,
        shuffling,
        you_won,
        bust
    )

    from blackjack import(
        Phase,
        hand_total,
        resolve_round
    )
except ModuleNotFoundError as me:
    print(f"{me}")
    sys.exit(1)

# Changing the file process name
setproctitle.setproctitle("blackjack_py_game")

"""Paths to images"""
bgPath = Path().absolute()/"images"/"table_img.jpeg"
cardPath = Path().absolute()/"images"/"cards"
buttonsPath = Path().absolute()/"images"/"buttons"
chipsPath = Path().absolute()/"images"/"chips"
bandsPath = Path().absolute()/"images"/"bands"

def get_card_path(suit:str)->str: # Path of image cards based on suit and filename
    Suit, fixed = suit[0], suit[1] + ".png"
    return cardPath/Suit/fixed
    
class CashOut: # Cashout text object
    @staticmethod
    def message():
        question = messagebox.askquestion(message="Take cash and leave?")
        return question # Returns yes or no

    def __init__(self, text:str, pos:Iterable, command=message):
        self.text = text
        self.command = command
        self.font = pg.font.Font(None, 60)
        self.text = self.font.render(text, True, (64, 239, 20))
        self.w, self.h = self.text.get_size()
        self.x, self.y = pos
        self.rect = pg.Rect(self.x, self.y, self.w, self.h)

    def pressed(self):
        mouse_pos = pg.mouse.get_pos()
        on_button = self.rect.collidepoint(mouse_pos)
        if on_button:
            asking_cashout = self.command()
            if asking_cashout == "yes":
                #print(asking_cashout)
                sys.exit(1)
            else:
                #print("Selected No Cash Out")
                return True
    
    def update(self):
        screen.blit(self.text, (self.x, self.y))

def reset(): # Reset the table after every round
    global phase
    global playerMoneyBetted
    global angle, speed, controller_chips
    global playerHand, opponentHand, playerHandValue, opponentHandValue
    global allspritesPlayer, allspritesOpponent, allspritesChips

    playerMoneyBetted = 0
    
    [sprite.kill() for sprite in allspritesPlayer.sprites()] # Delete the player cards sprites from their group
    [sprite.kill() for sprite in allspritesOpponent.sprites()] # Delete the opponent cards sprites from their group
    
    # Adding chips to a their sprites group
    for i in range(6):
        chip_type = select_chip(i)
        chip = Chip((angle, speed),chipsPath/chip_type , i, controller_chips + len(allspritesChips) * 120, 280)
        chip.rect.y = 280
        allspritesChips.add(chip)

    # Leave the both hands empty
    playerHand, playerHandValue = [], 0
    opponentHand, opponentHandValue = [], 0
    
    phase = "BETTING"

def give_card(who:str, loop_var:int = None)->int: # Gives cards
    global dealer, controller, allspritesPlayer, allspritesOpponent
    if who == "opponent":
        card_iterable = dealer.assign_card()
        suit = card_iterable[0]
        val = card_iterable[1]
        get_card_img = get_card_path(suit)
        if loop_var == 0:
            oppCard = MobileCard((angle, speed), cardPath/"back.png",
                                    (130, 110),
                                    controller + len(allspritesOpponent) * 30)
            oppCard.rect.y = 80
            oppCard.front_image = load_img(get_card_img, (130, 110))
            allspritesOpponent.add(oppCard)
            return val
        else:
            oppCard = MobileCard((angle, speed), get_card_img,
                                    (130, 110),
                                    controller + len(allspritesOpponent) * 30)
            oppCard.rect.y = 80
            allspritesOpponent.add(oppCard)
            return val
    
    elif who == "player":
        card_iterable = dealer.assign_card()
        suit = card_iterable[0]
        val = card_iterable[1]
        get_card_img = get_card_path(suit)
        plaCard = MobileCard((angle, speed), get_card_img,
                                    (130, 110),
                                    controller + len(allspritesPlayer) * 30, 570)
        plaCard.rect.y = 570
        allspritesPlayer.add(plaCard)
        return val

        

def main():
    pg.init()
    pg.font.init()
    global screen
    screen = pg.display.set_mode((1280,700))
    pg.display.set_caption("Game")

    # Background image
    bgImg = load_img(bgPath, (1280,700))

    # Create a surface
    background = pg.Surface(screen.get_size(), pg.SRCALPHA)
    background = background.convert()
    background.fill((0, 0, 0, 0))
    background.blit(bgImg[0], bgImg[1])

    # Vector components
    global angle, speed, controller_chips, controller
    speed = 10 # Speed of movement
    angle = 0 # direction of the vector

    controller = 530 # X limit position for cards
    controller_chips = 280 # X limit position for chips
    controller_selected_chips = 230 # Y limit for above for the select chip
    
    """Sprites Groups"""
    global allspritesPlayer, allspritesOpponent, allspritesChips

    # Player spriter group
    allspritesPlayer = pg.sprite.Group()
    
    # Opponent sprites group
    allspritesOpponent = pg.sprite.Group()

    # Pressed chips sprites group
    allspritesPressedChips = pg.sprite.Group()

    # Chips to choose
    allspritesChips = pg.sprite.Group()

    # Buttons sprites group
    spriterButtonsGroup = pg.sprite.Group()                  

    """Buttons sprites""" 
    dealbutton = DealButton(570, 460, buttonsPath/"deal_button.png",(130,90))
    hitbutton = HitButton(100, 300, buttonsPath/"hit_button.png", (130, 90))
    standbutton = StandButton(1020, 300, buttonsPath/"stand_button.png", (130, 90))
    resetbutton = ResetButton(100, 450,buttonsPath/"reset_button.png", (130, 90))
    splitbutton = SplitButton(100, 400, buttonsPath/"split_button.png", (130, 90))

    spriterButtonsGroup.add(hitbutton, standbutton, resetbutton)

    # Isolate the deal button on its own spritegroup
    spriteGroupDealButton = pg.sprite.GroupSingle(dealbutton)
    
    # Adding chips to a their sprites group
    for i in range(6):
        chip_type = select_chip(i)
        chip = Chip((angle, speed),chipsPath/chip_type , i, controller_chips + len(allspritesChips) * 120, 280)
        chip.rect.y = 280
        allspritesChips.add(chip)

    # Cash Out button
    cashout =  CashOut("Cash Out $",(50, 20))

    """Banks"""
    global playerMoneyBetted
    playerBank = 1000 # User bank
    playerMoneyBetted = 0
    OpponentBank = 1000 # Opponent bank

    """Texts"""
    hp = 10
    textFont = pg.font.Font(None, 60)
    myText = textFont.render(f"dealer.remaining_cards(theDeck)", True, (255, 255, 255))
    myTextArea = myText.get_rect()
    myTextArea.center = (1100,45)
    
    bankText = f"Bank: ${playerBank}"
    textFont2 = pg.font.Font(None, 60)
    myText2 = textFont2.render(bankText, True, (255, 255, 255))
    myTextArea2 = myText2.get_rect()
    myTextArea2.center = (170, 650)

    """State variables"""
    # State variable to display things or not
    global phase
    phase = "BETTING"

    """Banners""" 
    global black_jack
    black_jack = blackjack(bandsPath/"blackjack.jpeg", (400,100)) 

    """For the game-flow"""

    # Objects
    global dealer
    dealer = Dealer()
    player = Player()
    oppnonent = Opponent()

    #Hands
    global playerHand, opponentHand, opponentHandValue, playerHandValue
    playerHand = []
    playerHandValue = 0
    opponentHand = []
    opponentHandValue = 0

    chips_values = [1, 5, 25, 50, 100 , 500]
    deleted_chips = [] # Chips selected from the gambled chips stack
    mem_pressed_chips = [] # Track money betted with each chip selected

    screen.blit(background, (0,0))
    pg.display.flip()

    clock = pg.time.Clock()

    controlVar:bool = True
    while controlVar:
        clock.tick(60)
        screen.blit(myText, myTextArea)
        screen.blit(myText2, myTextArea2)

        # To update text in the mainloop re-rendering the text is neccesary
        myText = textFont.render(f"Remaining cards: {dealer.remaining_cards()}", True, (255, 255, 255))   
        myText2 = textFont2.render(f"Bank: {playerBank}", True, (255, 255 ,255)) 
        
        for event in pg.event.get():
            if event.type == pg.QUIT:
                controlVar = False
                return
            if event.type == pg.MOUSEBUTTONUP:
                cashout.pressed()

                """
                Delete last chip from chips in bet
                and undo the money betted. If there is
                enough money to take a chip that is deleted,
                that chip will be re-added to the gambling chips.

                Checked BEFORE selecting gambling chips so that clicking the
                pressed-chip stack cannot also click re-added chips sliding
                behind it (they spawn at x=0, y=280 and pass through x=40).
                """

                """Start the gambling moment"""
                if phase == Phase.BETTING.name:
                    if dealer.remaining_cards() < 25:
                        dealer.reset_deck()
                        dealer.shuffle_deck()        
                    undo_clicked = False
                    # Delete the chip from the selected chips stacks
                    for pressed_cps in reversed(allspritesPressedChips.sprites()):
                        if pressed_cps.rect.collidepoint(event.pos):
                            undo_clicked = True
                            playerBank += mem_pressed_chips[-1]
                            playerMoneyBetted -= mem_pressed_chips[-1]
                            #print(f"Returned: ${mem_pressed_chips[-1]}")
                            mem_pressed_chips.pop()
                            for index, val in enumerate(chips_values):
                                if playerBank >= val and val in deleted_chips:
                                    #print(f"chip of ${val} re-appears")
                                    chip_type = select_chip(index)
                                    reAdd_chip = Chip((angle, speed),chipsPath/chip_type , index, controller_chips + len(allspritesChips.sprites()) * 120, 280)
                                    reAdd_chip.rect.y = 280
                                    allspritesChips.add(reAdd_chip)
                                    deleted_chips.remove(val)
                            pressed_cps.kill()
                            break

                    # Only process gambling chip clicks if this click was not an undo,
                    # and ignore chips that are still sliding to their target position.
                    if not undo_clicked:
                        for cps in allspritesChips.sprites():
                            if cps.rect.x != cps.reference:
                                continue
                            chip_selected = cps.pressed() # Returns the value of the chip, e.g 500
                            if chip_selected:
                                """ If a chip is selected
                                then adding to the stack of selected chips
                                at the left side of the screen"""
                                #print(f"You are betting ${chip_selected}")
                                playerBank -= chip_selected
                                playerMoneyBetted += chip_selected
                                mem_pressed_chips.append(chip_selected)

                                """Delete the chip from the gambling chips
                                if there is not enough money to take one"""
                                for sprite in allspritesChips.sprites():
                                    if playerBank < sprite.num_val:
                                        deleted_chips.append(sprite.num_val)
                                        sprite.kill()

                                # Create a select chip sprites object and add it to a sprite group
                                get_chip_filename = select_chip(None, chip_selected)
                                pressedchip = PressedChip(chipsPath/get_chip_filename, chip_selected)
                                pressedchip.rect.y = controller_selected_chips + len(allspritesPressedChips.sprites()) * 2
                                pressedchip.rect.x = 40
                                allspritesPressedChips.add(pressedchip)
                                break

            
                    if playerMoneyBetted == 0 and dealbutton.pressed():
                        messagebox.showwarning(title="No Bet Setted", 
                                message="Set a bet.")
                        break
                    else:
                        # Can press the deal button only if only the other buttons are inactive
                        if phase == Phase.BETTING.name:
                            if dealer.remaining_cards() < 25:
                                dealer.reset_deck()
                                dealer.shuffle_deck()  
                            now = pg.time.get_ticks()
                            dealButton_pressed = dealbutton.pressed()                
                            if dealButton_pressed:
                                [sprite.kill() for sprite in allspritesChips.sprites()]
                                [sprite.kill() for sprite in allspritesPressedChips.sprites()]
                                phase = "PLAYER_TURN"
                                """ End of gambling moment"""        

                                # Assign first two cards to both player and opponent
                                for num in range(2):
                                    # Assign cards to player
                                    card_to_player = give_card("player")
                                    playerHand.append(card_to_player)
                                    playerHandValue = hand_total(playerHand)
                                   
                                    # Assign card to opponent
                                    card_to_opponent = give_card("opponent", num)
                                    opponentHand.append(card_to_opponent)
                                    opponentHandValue = hand_total(opponentHand)

                                check_round = resolve_round(playerHand, opponentHand, playerMoneyBetted)  
                                if check_round[0] == "BLACKJACK":
                                    if now - pg.time.get_ticks() == 500:
                                        print(check_round[0])
                                        playerBank += check_round[1]
                                        reset()
                                elif check_round[0] == "BUST":
                                    if now - pg.time.get_ticks() == 500:
                                        print(check_round[0])
                                        playerBank += check_round[1]
                                        reset()
                                elif check_round[0] == "YOU_WON":
                                    if now - pg.time.get_ticks() == 500:
                                        print(check_round[0])
                                        playerBank += check_round[1]
                                        reset()
                                else:
                                    if now - pg.time.get_ticks() == 500:
                                        print(check_round[0])
                                        playerBank += check_round[1]
                                        reset()
                                    

                # Hit button add a new card to the user hand
                if phase == Phase.PLAYER_TURN.name:
                    if dealer.remaining_cards() < 25:
                        dealer.reset_deck()
                        dealer.shuffle_deck()  
                    hit_button = hitbutton.pressed()
                    if hit_button:
                        # Calculate the x pos of the latest card based on the length of the sprite group
                        additional_card = dealer.assign_card()
                        suit = additional_card[0]
                        card_value = additional_card[-1]
                        card_path = get_card_path(suit)
                        playerHand.append(card_value)
                        playerHandValue = hand_total(playerHand)
                        latest_card_pos = len(allspritesPlayer.sprites()) * 30
                        plaCard = MobileCard((angle, speed), card_path,
                                                        (130, 110),
                                                        controller + latest_card_pos, 570)
                        plaCard.rect.y = 570
                        allspritesPlayer.add(plaCard)
                        print(f"Cards remainings: {dealer.remaining_cards()}")
                    
                    reset_board= resetbutton.pressed()
                    if reset_board:
                        reset()
                        phase = "BETTING"
                     



    
        # Re-blit the surface removes tale of sprites
        screen.blit(background, (0,0)) 
        screen.blit(myText, myTextArea)
        screen.blit(myText2, myTextArea2)

        cashout.update() # Blit the cashout text

        # Rendering sprite objects
        if phase == Phase.BETTING.name:
            spriteGroupDealButton.update()
            spriteGroupDealButton.draw(screen)
        if phase == Phase.PLAYER_TURN.name: # Display player cards on the screen
            allspritesOpponent.update()
            allspritesOpponent.draw(screen)
            allspritesPlayer.update()
            allspritesPlayer.draw(screen)
        if phase == Phase.PLAYER_TURN.name: # Kills deal button and shows the others(hit, stand, double)
            spriterButtonsGroup.update()
            spriterButtonsGroup.draw(screen)
        
        allspritesChips.update()
        allspritesChips.draw(screen)
        allspritesPressedChips.update()
        allspritesPressedChips.draw(screen)

        background.blit(bgImg[0], bgImg[1])
        pg.display.flip()


    pg.quit()

if __name__ == "__main__":
    main()
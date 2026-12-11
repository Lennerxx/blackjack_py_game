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
        HitButton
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


def get_card_path(suit:str)->str: # Path of image cards base on suit and filename
    Suit, fixed = suit[0], suit[1] + ".png"
    return cardPath/Suit/fixed
    
""" Cash out object
Uses text as a button"""
class CashOut:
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
    speed = 10 # Speed of movement
    angle = 0 # direction of the vector

    controller = 530 # X limit position for cards
    controller_chips = 300 # X limit position for chips
    controller_selected_chips = 230 # Y limit for above for the select chip
    
    """Sprites Groups"""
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
    dealbutton = DealButton(1020, 300, buttonsPath/"deal_button.png",(130,90))
    hitbutton = HitButton(100, 300, buttonsPath/"hit_button.png", (130, 90))
    standbutton = StandButton(1020, 300, buttonsPath/"stand_button.png", (130, 90))
    splitbutton = SplitButton(100, 400, buttonsPath/"split_button.png", (130, 90))

    spriterButtonsGroup.add(hitbutton, standbutton)

    """Deal button will disapear once it is pressed"""
    spriteGroupDealButton = pg.sprite.GroupSingle(dealbutton)
    
    # Adding chips to a their sprites group
    for i in range(6):
        chip_type = select_chip(i)
        chip = Chip((angle, speed),chipsPath/chip_type , i, controller_chips + len(allspritesChips) * 100, 250)
        chip.rect.y = 250
        allspritesChips.add(chip)

    # Cash Out button
    cashout =  CashOut("Cash Out $",(50, 20))

    """Banks"""
    playerBank = 1000 # User bank
    playerMoneyBetted = 0
    OpponentBank = 1000 # Opponent bank

    """Texts"""
    hp = 10
    textFont = pg.font.Font(None, 60)
    myText = textFont.render(f"Text: {hp}", True, (255, 255, 255))
    myTextArea = myText.get_rect()
    myTextArea.center = (1100,45)
    
    bankText = f"Bank: ${playerBank}"
    textFont2 = pg.font.Font(None, 60)
    myText2 = textFont2.render(bankText, True, (255, 255, 255))
    myTextArea2 = myText2.get_rect()
    myTextArea2.center = (170, 650)

    """State variables"""
    # State variable to display the player cards on the screen
    player_cards_state = "inactive"
    dealtButtonState = "inactive"

    """For the game-flow"""

    # Objects
    dealer = Dealer()
    player = Player()
    oppnonent = Opponent()

    dealer.deck = Deck
    theDeck = dealer.deck

    #Hands
    playerHand = []
    opponentHand = []

    chips_values = [1, 5, 25, 50, 100 , 500]
    deleted_chips = []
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
        myText = textFont.render(f"Text {hp}", True, (255, 255, 255))   
        myText2 = textFont2.render(f"Bank: {playerBank}", True, (255, 255 ,255)) 
        
        for event in pg.event.get():
            if event.type == pg.QUIT:
                controlVar = False
                return
            if event.type == pg.MOUSEBUTTONUP:
                
                cashout.pressed()
                
                for cps in allspritesChips.sprites():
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

                        # Create a pressed chip sprites object
                        get_chip_filename = select_chip(None, chip_selected)
                        pressedchip = PressedChip(chipsPath/get_chip_filename, chip_selected)
                        pressedchip.rect.y = controller_selected_chips + len(allspritesPressedChips.sprites()) * 2
                        pressedchip.rect.x = 40
                        allspritesPressedChips.add(pressedchip)

                """
                Delete last chip from chips in bet
                and undo the money betted. If there is 
                enough money to take a chip that is deleted,
                that chip will be re-added to the gambling chips
                """
                # Delete the chip from the selected chips stacks
                for pressed_cps in reversed(allspritesPressedChips.sprites()):
                    if pressed_cps.rect.collidepoint(event.pos):
                        playerBank += mem_pressed_chips[-1]
                        #print(f"Returned: ${mem_pressed_chips[-1]}")
                        mem_pressed_chips.pop()
                        for index, val in enumerate(chips_values):
                            if playerBank >= val and val in deleted_chips:
                                #print(f"chip of ${val} re-appears")
                                chip_type = select_chip(index)
                                reAdd_chip = Chip((angle, speed),chipsPath/chip_type , i, controller_chips + len(allspritesChips.sprites()) * 100, 250)
                                reAdd_chip.rect.y = 250
                                allspritesChips.add(reAdd_chip)
                                deleted_chips.remove(val)
                        pressed_cps.kill() 
                        break   

                # Hit button add a new card to the user hand
                hit_button = hitbutton.pressed()
                if hit_button:
                    # Calculate the x pos of the latest card based on the length of the sprite group
                    latest_card_pos = len(allspritesPlayer.sprites()) * 30
                    plaCard = MobileCard((angle, speed), cardPath/"diamonds"/"6_of_diamonds.png",
                                                 (130, 110),
                                                 controller + latest_card_pos, 570)
                    plaCard.rect.y = 570
                    allspritesPlayer.add(plaCard)

                if playerMoneyBetted == 0:
                    messagebox.showwarning(title="No Bet Setted", 
                            message="Set a bet.")
                    break
                else:
                    dealButton_pressed = dealbutton.pressed()                
                    if dealButton_pressed:
                        [sprite.kill() for sprite in allspritesChips.sprites()]
                        [sprite.kill() for sprite in allspritesPressedChips.sprites()]
                        player_cards_state = "active"
                        dealtButtonState = "active"
                        spriteGroupDealButton.remove()
                        dealbutton.kill()

                        """Here start the game logic"""
                        controlVar1 = True

                        # Assign first two cards to both player and opponent
                        for card in range(2):
                            # Assign cards to player
                            card_assigned1 = dealer.assign_card()
                            suit = card_assigned1[0]
                            card_to_player = card_assigned1[1]

                            if 11 in playerHand and card_to_player == 11:
                                playerHand.append(card_to_player)
                                controlVar1 = False
                            playerHand.append(card_to_player)
                            get_card_img = get_card_path(suit)
                            plaCard = MobileCard((angle, speed), get_card_img,
                                                          (130, 110),
                                                          controller + len(allspritesPlayer) * 30, 570)
                            plaCard.rect.y = 570
                            allspritesPlayer.add(plaCard)

                            # Assign card to opponent
                            card_assigned2 = dealer.assign_card()
                            suit = card_assigned2[0]
                            card_to_opponent = card_assigned2[1]

                            if 11 in opponentHand and card_to_opponent == 11:
                                opponentHand.append(card_to_opponent)
                                controlVar1 = True
                            opponentHand.append(card_to_opponent)
                            get_card_img = get_card_path(suit)
                            if card == 0:
                                oppCard = MobileCard((angle, speed), cardPath/"back.png",
                                                        (130, 110),
                                                        controller + len(allspritesOpponent) * 30)
                                oppCard.rect.y = 80
                                allspritesOpponent.add(oppCard)
                            else:
                                oppCard = MobileCard((angle, speed), get_card_img,
                                                        (130, 110),
                                                        controller + len(allspritesOpponent) * 30)
                                oppCard.rect.y = 80
                                allspritesOpponent.add(oppCard)







        # Re-blit the surface removes tale of sprites
        screen.blit(background, (0,0)) 
        screen.blit(myText, myTextArea)
        screen.blit(myText2, myTextArea2)

        cashout.update() # Blit the cashout text

        # Rendering sprite objects
        spriteGroupDealButton.update()
        spriteGroupDealButton.draw(screen)
        if player_cards_state == "active": # Put player cards on the screen
            allspritesOpponent.update()
            allspritesOpponent.draw(screen)
            allspritesPlayer.update()
            allspritesPlayer.draw(screen)
        if dealtButtonState == "active": # Kills deal button and shows the others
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
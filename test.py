try:
    import pygame as pg
    import sys
    from mobilecard import MobileCard
    from loadImage import load_img
    from pathlib import Path
    from typing import Iterable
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
        select_chip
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
                print(asking_cashout)
                sys.exit(1)
            else:
                print("Selected No Cash Out")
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
    counter = 0
    controller_chips = 400 # X limit position for chips

    # Player spriter group
    allspritesPlayer = pg.sprite.Group()

    # State variable to display the player cards on the screen
    player_cards_state = "inactive"
    
    # Opponent sprites group
    allspritesOpponent = pg.sprite.Group()

    # Adding player sprites to their sprite group
    for i in range(4):
        if i == 0:
            oppCard = MobileCard((angle, speed), cardPath/"back.png",
                                 (130, 110),
                                 controller + counter)
            oppCard.rect.y = 80
            allspritesOpponent.add(oppCard)
            counter += 30
        else:
            oppCard = MobileCard((angle, speed), cardPath/"spades"/"4_of_spades.png",
                                    (130, 110),
                                    controller + counter)
            oppCard.rect.y = 80
            allspritesOpponent.add(oppCard)
            counter += 30
    counter = 0

    # Adding opponent sprites to their sprite group
    for _ in range(4):
        plaCard = MobileCard((angle, speed), cardPath/"diamonds"/"6_of_diamonds.png",
                              (130, 110),
                              controller + counter, 570)
        plaCard.rect.y = 570
        allspritesPlayer.add(plaCard)
        counter += 30
    counter = 0

    """Sprite group of buttons"""
    spriterButtonsGroup = pg.sprite.Group()
    dealbutton = DealButton(1020, 300, buttonsPath/"deal_button.png",(130,90))
    hitbutton = HitButton(100, 230, buttonsPath/"hit_button.png", (130, 90))
    standbutton = StandButton(1020, 300, buttonsPath/"stand_button.png", (130, 90))
    splitbutton = SplitButton(100, 400, buttonsPath/"split_button.png", (130, 90))

    spriterButtonsGroup.add(hitbutton, standbutton, splitbutton)

    """Deal button will disapear once it is pressed"""
    dealtButtonState = "inactive"
    spriteGroupDealButton = pg.sprite.GroupSingle(dealbutton)
    
    """Gambling chips spriter group"""
    allspritesChips = pg.sprite.Group()
    
    # Adding chips to a their sprites group
    for i in range(6):
        chip_type = select_chip(i)
        chip = Chip((angle, speed),chipsPath/chip_type ,controller_chips + counter, 250)
        chip.rect.y = 250
        allspritesChips.add(chip)
        counter += 60
    counter = 0

    # Cash Out button
    cashout =  CashOut("Cash Out $",(50, 20))

    """Testing texts objects to show on the screen"""
    hp = 10
    textFont = pg.font.Font(None, 60)
    myText = textFont.render(f"Text: {hp}", True, (255, 255, 255))
    myTextArea = myText.get_rect()
    myTextArea.center = (1100,45)

    bankMoney = 1000
    bankText = f"Bank: ${bankMoney}"
    textFont2 = pg.font.Font(None, 60)
    myText2 = textFont2.render(bankText, True, (255, 255, 255))
    myTextArea2 = myText2.get_rect()
    myTextArea2.center = (170, 650)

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
        
        for event in pg.event.get():
            if event.type == pg.QUIT:
                controlVar = False
                return
            if event.type == pg.MOUSEBUTTONUP:
                cashout_question = cashout.pressed()
                if cashout_question:
                   hp -= 1
                dealButton_pressed = dealbutton.pressed()
                if dealButton_pressed:
                    [sprite.kill() for sprite in allspritesChips.sprites()]
                    player_cards_state = "active"
                    dealtButtonState = "active"
                    spriteGroupDealButton.remove()
                    dealbutton.kill()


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

        background.blit(bgImg[0], bgImg[1])
        pg.display.flip()


    pg.quit()

if __name__ == "__main__":
    main()
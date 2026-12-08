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
except ModuleNotFoundError as me:
    print(f"{me}")
    sys.exit(1)

# Changing the file process name
setproctitle.setproctitle("blackjack")

"""Path images"""
bgPath = Path().absolute()/"images"/"table_img.jpeg"
cardPath = Path().absolute()/"images"/"cards"
buttonsPath = Path().absolute()/"images"/"buttons"

# Cash out object
class CashOut:

    @staticmethod
    def message():
        question = messagebox.askquestion(message="Take cash and leave?")
        return question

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
        click = pg.mouse.get_pressed()
        if on_button:
            asking_cashout = self.command()
            if asking_cashout:
                print(asking_cashout)
            else:
                print("Selected NO")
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
    speed = 10
    angle = 0 # direction of the vector

    controller = 530 # X position reference for cards
    counter = 0

    # Opponent sprites group
    allspritesOpponent = pg.sprite.Group()

    # Player spriter group
    allspriterPlayer = pg.sprite.Group()

    # Adding player sprites to its sprite group
    for _ in range(4):
        oppCard = MobileCard((angle, speed), controller + counter)
        oppCard.rect.y = 80
        allspritesOpponent.add(oppCard)
        counter += 30
    counter = 0

    # Adding opponent sprites to its sprite group
    for _ in range(4):
        plaCard = MobileCard((angle, speed), controller + counter, 570)
        plaCard.rect.y = 570
        allspriterPlayer.add(plaCard)
        counter += 30
    counter = 0

    # Sprite groub of buttons
    spriterButtonsGroup = pg.sprite.Group(
        DealButton(1020, 230, buttonsPath/"deal_button.png",(130,90)),
        HitButton(100, 230, buttonsPath/"hit_button.png", (130, 90)),
        StandButton(1020, 400, buttonsPath/"stand_button.png", (130, 90)),
        SplitButton(100, 400, buttonsPath/"split_button.png", (130, 90)),
    )

    cashout =  CashOut("Cash Out $",(140, 20))

    hp = 10
    textFont = pg.font.Font(None, 60)
    myText = textFont.render(f"Text: {hp}", True, (255, 255, 255))
    myTextArea = myText.get_rect()
    myTextArea.center = (1100,45)

    bankText = "Bank: "
    textFont2 = pg.font.Font(None, 60)
    myText2 = textFont2.render(bankText, True, (255, 255, 255))
    myTextArea2 = myText2.get_rect()
    myTextArea2.center = (140, 660)

    screen.blit(background, (0,0))
    pg.display.flip()

    clock = pg.time.Clock()

    controlVar:bool = True
    while controlVar:
        clock.tick(60)
        screen.blit(myText, myTextArea)
        screen.blit(myText2, myTextArea2)    
        
        for event in pg.event.get():
            if event.type == pg.QUIT:
                controlVar = False
                return
            if event.type == pg.MOUSEBUTTONUP:
                cashout.pressed()

        
        screen.blit(background, (0,0)) # Re-blit the surface removes tale of images from the screen
        screen.blit(myText, myTextArea)
        screen.blit(myText2, myTextArea2)

        cashout.update() # Blit the cashout text

        allspritesOpponent.update()
        allspritesOpponent.draw(screen)
        allspriterPlayer.update()
        allspriterPlayer.draw(screen)
        spriterButtonsGroup.update()
        spriterButtonsGroup.draw(screen)

        background.blit(bgImg[0], bgImg[1])
        pg.display.flip()

    pg.quit()

if __name__ == "__main__":
    main()
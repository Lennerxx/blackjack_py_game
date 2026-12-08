try:
    import pygame as pg
    import sys
    from pathlib import Path
    from typing import Iterable

    if not pg.font:
        raise "Warning, fonts disabled"
    if not pg.mixer:
        raise "Warning, sound disabled"
except ModuleNotFoundError as e:
    print(f"Couldn't load module. {e}")
    sys.exit(1)


cards_dir = Path().absolute()/"images"/"cards"
background_dir = Path().absolute()/"images"/"table_img.jpeg"
buttons_path = Path().absolute()/"images"

"""Game object classes"""    

class Background(pg.sprite.Sprite):
    def __init__(self,img_file:str, location:Iterable, dimensions:Iterable):
        try:
            pg.sprite.Sprite.__init__(self)
            self.img = pg.image.load(img_file)
            self.img = pg.transform.scale(self.img, dimensions)
            self.rect = self.img.get_rect()
            self.rect.left, self.rect.top = location
        except FileNotFoundError:
            print(f"--Couldn't load image: {img_file}--")
            sys.exit(1)
        
class CardImg(pg.sprite.Sprite):
    def __init__(self, img_file:str, location:Iterable, size:Iterable =None):
        try:
            pg.sprite.Sprite.__init__(self)
            self.img = pg.image.load(img_file)
            if size:
                self.img = pg.transform.scale(self.img,size)
            else:
                self.img = pg.transform.scale(self.img, (140,160))
            self.img = self.img.convert()
            self.rect = self.img.get_rect()
            self.rect.left, self.rect.top = location
        except FileNotFoundError:
            print(f"--Couldn't load: {img_file}--")
            sys.exit(1)

class Chip(pg.sprite.Sprite):
    pass

class Bank(pg.sprite.Sprite):
    pass

class DealerHandCounter(pg.sprite.Sprite):
    pass

class PlayerHandCounter(pg.sprite.Sprite):
    pass

class HitButton(pg.sprite.Sprite):
    def __init__(self, filename:str, location:Iterable, size:Iterable = None):
        try:
            pg.sprite.Sprite.__init__(self)
            self.img = pg.image.load(filename)
            self.img = pg.transform.scale(self.img, size)
            self.img = self.img.convert()
            self.rect = self.img.get_rect()
            self.rect.left, self.rect.top = location
        except FileNotFoundError:
            print(f"--Couldn't load {filename}--")
            sys.exit(1)

class StandButton(pg.sprite.Sprite):
    def __init__(self, filename:str, location:Iterable, size:Iterable = None):
        try:
            pg.sprite.Sprite.__init__(self)
            self.img = pg.image.load(filename)
            self.img = pg.transform.scale(self.img, size)
            self.img = self.img.convert()
            self.rect = self.img.get_rect()
            self.rect.left, self.rect.top = location
        except FileNotFoundError:
            print(f"--Couldn't load {filename}--")
            sys.exit(1)

class SplitButton(pg.sprite.Sprite):
    def __init__(self, filename:str, location:Iterable, size:Iterable = None):
        try:
            pg.sprite.Sprite.__init__(self)
            self.img = pg.image.load(filename)
            self.img = pg.transform.scale(self.img, size)
            self.img = self.img.convert()
            self.rect = self.img.get_rect()
            self.rect.left, self.rect.top = location
        except FileNotFoundError:
            print(f"--Couldn't load {filename}--")
            sys.exit(1)

class MobileCard(pg.sprite.Sprite):
    def __init__(self, filename:str, location:Iterable, 
                 size:Iterable = None,
                 vector=None):
        try:
            self.img = pg.image.load(filename)
            self.img = pg.transform.scale(self.img, size)
            self.img = self.img.convert()
            self.rect = self.img.get_rect()
            self.rect.left, self.rect.top = location
        except FileNotFoundError:
            print(f"Couldn't load {filename}")
            sys.exit(1)
    

    
def main():
    try:
        pg.init()
        pg.font.init()
        clock = pg.time.Clock()
        
        # Surface
        screen = pg.display.set_mode((1280,700))
        pg.display.set_caption("BlackJack")

        # Background image
        backgroundImg = Background(background_dir, [0,0],(1280, 700))

        # Test cards
        card = CardImg(cards_dir/"hearts"/"2_of_hearts.png",(580,90))
        card2 = CardImg(cards_dir/"hearts"/"3_of_hearts.png",(580, 470))
        tranparent_card = CardImg(Path().absolute()/"images"/"transparent_card.png",(970,15),(40,50))


        # Buttons
        hit_button = HitButton(buttons_path/"hit_button.jpeg", (90,220), (130,90))
        stand_button = StandButton(buttons_path/"stand_button.jpeg", (1060,220),
                                   (130, 90))
        split_button = SplitButton(buttons_path/"split_button.jpeg",(90,340),
                                   (130,90))

        # Set a surface
        background = pg.Surface(screen.get_size())
        background = background.convert()
        background.fill((255,255,255))
        
        # Blit an image as background of the surface
        background.blit(backgroundImg.img, backgroundImg.rect)
        
        font = pg.font.Font(None,60)
        text = font.render("Look at here!", True, (255,255,255))
        textpos = text.get_rect()
        textpos.right = background.get_rect().right

        screen.blit(background, (0,0))
        pg.display.flip()

        controlVar:bool = True
        while controlVar:
            clock.tick(60)
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    controlVar = False
                elif event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
                    controlVar = False

            screen.blit(background, (0,0))
            # Blitting objects into the Surface
            background.blit(text, textpos)
            background.blit(card.img, card.rect)
            background.blit(card2.img, card2.rect)
            background.blit(tranparent_card.img, tranparent_card.rect)
            background.blit(hit_button.img, hit_button.rect)
            background.blit(stand_button.img, stand_button.rect)
            background.blit(split_button.img, split_button.rect)
            pg.display.flip()

        pg.quit()
    except AttributeError as ae:
        print(f"--{ae}--")

if __name__ == "__main__":
    main()
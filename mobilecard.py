try:
    import pygame as pg
    from pathlib import Path
    import math
    import sys
    from typing import Iterable
    from loadImage import load_img
except ModuleNotFoundError as mde:
    print(mde)
    sys.exit(1)



"""Path images"""
bgPath = Path().absolute()/"images"/"table_img.jpeg"
cardPath = Path().absolute()/"images"/"cards"



class MobileCard(pg.sprite.Sprite):
    def __init__(self, vector:Iterable, reference:int = None, recty:int = None):
        pg.sprite.Sprite.__init__(self)
        # self.rect represents the dimensions of the sprite
        self.image, self.rect = load_img(cardPath/"hearts"/"4_of_hearts.png",
                                        (130, 110))
        screen = pg.display.get_surface()
        self.area = screen.get_rect()
        self.rect_img = self.image.get_rect()
        self.vector = vector
        self.reference = reference
        self.on_card = None
        self.recty = recty

    def update(self):
        # Simulate animation when the mouse pointer is above a card
        mouse_pos = pg.mouse.get_pos()
        self.on_card = self.rect.collidepoint(mouse_pos)
        if self.on_card and self.recty == 570 and self.rect.x == self.reference:
            if self.rect.y == 560:
                return
            self.rect.y -= 10
            return
        if not self.on_card and self.recty == 570 and self.rect.x == self.reference:
            if self.rect.y < 570:
                self.rect.y += 10
                return
            
        # Stop the x movement of the cards
        if self.reference and self.rect.x == self.reference:
            return
        else:
            newpos = self.calcnewpos(self.rect, self.vector)
            self.rect = newpos
            #angle, z = self.vector # z is the speed, angle is the direction
        
    

    # Method that calculates the new position of the sprite 
    def calcnewpos(self, rect, vector:Iterable):
        angle, z = vector
        dx, dy = z*math.cos(angle), z*math.sin(angle)
        return rect.move(dx, dy)
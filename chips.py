try:
    import pygame as pg
    import sys
    from typing import Iterable,Union, Optional
    from pathlib import Path
    from loadImage import load_img
    import math
except ModuleNotFoundError as mnfe:
    print(mnfe)
    sys.exit(1)


def select_chip(val:Optional[Union[int, None]] =  None, val2:Optional[Union[int, None]] = None)->str:
    if val == 0 or val2 == 1:
        return "chip1.png"
    elif val == 1 or val2 == 5:
        return "chip5.png"
    elif val == 2 or val2 == 25:
        return "chip25.png"
    elif val == 3 or val2 == 50:
        return "chip50.png"
    elif val == 4 or val2 == 100:
        return "chip100.png"
    elif val == 5 or val2 == 500:
        return "chip500.png"

def val_of_chip(val:int)->int:
    if val == 0:
        return 1
    elif val == 1:
        return 5
    elif val == 2:
        return 25
    elif val == 3:
        return 50
    elif val == 4:
        return 100
    elif val == 5:
        return 500
    

class Chip(pg.sprite.Sprite):
    def __init__(self, vector:Iterable, filename:str, chip_val:int, reference:int = None, recty:int = None):
        pg.sprite.Sprite.__init__(self, )
        self.image, self.rect = load_img(filename, (130,130))
        screen = pg.display.get_surface()
        self.area = screen.get_rect()
        self.rect_img = self.image.get_rect()
        self.vector = vector
        self.reference = reference
        self.recty = recty
        self.on_chip = None
        self.chip_val = chip_val
        self.num_val = val_of_chip(self.chip_val)

    def pressed(self):
        mouse_pos = pg.mouse.get_pos()
        on_chip = self.rect.collidepoint(mouse_pos)
        if on_chip:
            self.num_val = val_of_chip(self.chip_val)
            return self.num_val


    def update(self):
        mouse_pos = pg.mouse.get_pos()
        self.on_chip = self.rect.collidepoint(mouse_pos)
        if self.on_chip and self.recty == 280 and self.rect.x == self.reference:
            if self.rect.y == 265:
                return
            self.rect.y -= 15
            return
        if not self.on_chip and self.recty == 280 and self.rect.x == self.reference:
            if self.rect.y < 280:
                self.rect.y += 15
                return

        if self.reference and self.rect.x == self.reference:
            return
        else:
            newpos = self.calcnewpos(self.rect, self.vector)
            self.rect = newpos


    # Calculate the new position of the sprite
    def calcnewpos(self, rect:Iterable, vector:Iterable):
        angle, z = vector
        dx, dy = z*math.cos(angle), z*math.sin(angle)
        return rect.move(dx, dy)


# Class for the selected chips
class PressedChip(pg.sprite.Sprite):
    def __init__(self, filename:str, chip_val:int):
        pg.sprite.Sprite.__init__(self)
        self.image, self.rect = load_img(filename, (130, 130))
        screen = pg.display.get_surface()
        self.area = screen.get_rect()
        self.rect_img = self.image.get_rect()
        self.on_chip = None
        self.chip_val = chip_val

    def pressed(self):
        mouse_pos = pg.mouse.get_pos()
        on_chip = self.rect.collidepoint(mouse_pos)
        if on_chip:
            return self.chip_val
        
    def update(self):
        pass


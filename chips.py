try:
    import pygame as pg
    import sys
    from typing import Iterable
    from pathlib import Path
    from loadImage import load_img
    import math
except ModuleNotFoundError as mnfe:
    print(mnfe)
    sys.exit(1)


def select_chip(val:int)->str:
    if val == 0:
        return "chip1.png"
    elif val == 1:
        return "chip5.png"
    elif val == 2:
        return "chip25.png"
    elif val == 3:
        return "chip50.png"
    elif val == 4:
        return "chip100.png"
    elif val == 5:
        return "chip500.png"
    elif val == 6:
        return "chip1000.png"

class Chip(pg.sprite.Sprite):
    def __init__(self, vector:Iterable, filename:str, reference:int = None, recty:int = None):
        pg.sprite.Sprite.__init__(self, )
        self.image, self.rect = load_img(filename, (130,130))
        screen = pg.display.get_surface()
        self.area = screen.get_rect()
        self.rect_img = self.image.get_rect()
        self.vector = vector
        self.reference = reference
        self.recty = recty
        self.on_chip = None

    def update(self):
        mouse_pos = pg.mouse.get_pos()
        self.on_chip = self.rect.collidepoint(mouse_pos)
        if self.on_chip and self.recty == 250 and self.rect.x == self.reference:
            if self.rect.y == 150:
                return
            self.rect.y -= 100
            return
        if not self.on_chip and self.recty == 250 and self.rect.x == self.reference:
            if self.rect.y < 250:
                self.rect.y += 100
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
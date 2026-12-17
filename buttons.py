try:
    import sys
    import pygame as pg
    from loadImage import load_img
    from typing import Iterable
except ModuleNotFoundError as mdf:
    print(mdf)
    sys.exit(1)
    

class HitButton(pg.sprite.Sprite):
    def __init__(self, x:int, y:int, filename:str, img_size:Iterable):
        pg.sprite.Sprite.__init__(self)
        self.image, self.rect = load_img(filename, img_size)
        self.rect.left, self.rect.top = x, y
        self.on_button = None
        self.mouse_pos = None

    def pressed(self):
        mouse_pos = pg.mouse.get_pos()
        on_button = self.rect.collidepoint(mouse_pos)
        if on_button:
            return True

    def update(self):
        pass

class StandButton(pg.sprite.Sprite):
    def __init__(self, x:int, y:int, filename:str, img_size:Iterable):
            pg.sprite.Sprite.__init__(self)
            self.image, self.rect = load_img(filename, img_size)
            self.rect.left, self.rect.top = x, y
            self.on_button = None
            self.mouse_pos = None

    def pressed(self):
        mouse_pos = pg.mouse.get_pos()
        on_button = self.rect.collidepoint(mouse_pos)
        if on_button:
            return True
    
    def update(self):
        pass

class DealButton(pg.sprite.Sprite):
    def __init__(self, x:int, y:int, filename:str, img_size:Iterable):
        pg.sprite.Sprite.__init__(self)
        self.image, self.rect = load_img(filename, img_size)
        self.rect.left, self.rect.top = x, y
        self.on_button = False
        self.mouse_pos = None

    def pressed(self):
        mouse_pos = pg.mouse.get_pos()
        on_button = self.rect.collidepoint(mouse_pos)
        if on_button:
            return True

    def update(self):
        pass

class SplitButton(pg.sprite.Sprite):
    def __init__(self, x:int, y:int, filename:str, img_size:Iterable):
            pg.sprite.Sprite.__init__(self)
            self.image, self.rect = load_img(filename, img_size)
            self.rect.left, self.rect.top = x, y
            self.on_button = None
            self.mouse_pos = None

    def pressed(self):
        mouse_pos = pg.mouse.get_pos()
        on_button = self.rect.collidepoint(mouse_pos)
        if on_button:
            return True
    
    def update(self):
        pass

class DoubleButton(pg.sprite.Sprite):
    def __init__(self, x:int, y:int, filename:str, img_size:Iterable):
        pg.sprite.Sprite.__init__(self)
        self.image, self.rect = load_img(filename, img_size)
        self.rect.left, self.rect.top = x, y
        self.on_button = None
        self.mouse_pos = None

    def pressed(self):
        mouse_pos = pg.mouse.get_pos()
        on_button = self.rect.collidepoint(mouse_pos)
        if on_button:
            return True

    def update(self):
        pass
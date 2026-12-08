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
        """
        mouse_pos = pg.mouse.get_pos()
        self.on_button = self.rect.collidepoint(mouse_pos)
        click = pg.mouse.get_pressed()

        if self.on_button:
            if click[0]:
                return True
        self.mouse_pos = mouse_pos
        """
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
        """
        mouse_pos = pg.mouse.get_pos()
        self.on_button = self.rect.collidepoint(mouse_pos)
        click = pg.mouse.get_pressed()

        if self.on_button:
            if click[0]:
                print("You have pressed the stand button")
                self.kill()
        self.mouse_pos = mouse_pos
        """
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
        """
        mouse_pos = pg.mouse.get_pos()
        self.on_button = self.rect.collidepoint(mouse_pos)
        click = pg.mouse.get_pressed()
        if self.on_button:
            if click[0]:
                return True
    
        self.mouse_pos = mouse_pos
        """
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
        """
        mouse_pos = pg.mouse.get_pos()
        self.on_button = self.rect.collidepoint(mouse_pos)
        click = pg.mouse.get_pressed()

        if self.on_button:
            if click[0]:
                return True
        self.mouse_pos = mouse_pos
        """
        pass
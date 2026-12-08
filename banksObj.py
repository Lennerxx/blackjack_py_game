try:
    import pygame as pg
    import sys
except ModuleNotFoundError as mnfe:
    print(mnfe)
    sys.exit(1)



class Bank(pg.sprite.Sprite):
    def __init__(self,):
        pg.sprite.Sprite.__init__(self)
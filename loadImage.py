try:
    import pygame as pg
    import sys
    from typing import Iterable
except ModuleNotFoundError as mdf:
    print(mdf)

def load_img(filename:str, size:Iterable):
    try:
        img = pg.image.load(filename).convert_alpha()
        img = pg.transform.scale(img, size)
        img = img.convert()
        rect = img.get_rect()
        rect.left, rect.top = [0, 0]
        return  img, rect
    except FileNotFoundError:
        print(f"--Couldn't locate {filename}--")
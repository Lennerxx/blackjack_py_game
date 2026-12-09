try:
    import pygame as pg
    import sys
    from typing import Iterable
except ModuleNotFoundError as mdf:
    print(mdf)

def load_img(filename:str, size:Iterable):
    try:
        img = pg.image.load(filename).convert_alpha() # Convert the images backgrounds into transparents
        img = pg.transform.smoothscale(img, size) # smoothscale gives cleaner edges
        rect = img.get_rect()
        rect.left, rect.top = [0, 0]
        return  img, rect
    except FileNotFoundError:
        print(f"--Couldn't locate {filename}--")
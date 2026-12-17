try:
    import sys
    from loadImage import load_img
    import pygame as pg
    from typing import Iterable
except ModuleNotFoundError as mnfe:
    print(mnfe)
    sys.exit(1)


def blackjack(path:str, size:Iterable):
    final = load_img(path, size)
    return final

def shuffling(path:str, size:Iterable):
    final = load_img(path, size)
    return final

def you_won(path:str, size:Iterable):
    final = load_img(path, size)
    return final

def bust(path:str, size:Iterable):
    final = load_img(path, size)
    return final

def push(path:str, size:Iterable):
    final = load_img(path, size)
    return final

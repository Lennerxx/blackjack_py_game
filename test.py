try:
    import sys
    from pathlib import Path
    from tkinter import messagebox
    from typing import Iterable

    import pygame as pg
    import setproctitle

    from gamestate import GameState
    from loadImage import load_img
except ModuleNotFoundError as me:
    print(f"{me}")
    sys.exit(1)

# Set the process name
setproctitle.setproctitle("blackjack_py_game")

BG_PATH = Path(__file__).resolve().parent / "images" / "table_img.jpeg"


class CashOut:
    """Clickable 'Cash Out $' label in the top-left corner."""

    @staticmethod
    def message():
        return messagebox.askquestion(message="Take cash and leave?")

    def __init__(self, text: str, pos: Iterable, command=message):
        self.command = command
        self.font = pg.font.Font(None, 60)
        self.surface = self.font.render(text, True, (64, 239, 20))
        self.x, self.y = pos
        self.rect = self.surface.get_rect(topleft=(self.x, self.y))

    def pressed(self) -> bool:
        """Returns True if the user confirmed cashing out."""
        mouse_pos = pg.mouse.get_pos()
        if self.rect.collidepoint(mouse_pos):
            return self.command() == "yes"
        return False

    def draw(self, screen: pg.Surface) -> None:
        screen.blit(self.surface, (self.x, self.y))


def main():
    pg.init()
    pg.font.init()

    screen = pg.display.set_mode((1280, 700))
    pg.display.set_caption("Blackjack")

    bg_img, bg_rect = load_img(BG_PATH, (1280, 700))
    background = pg.Surface(screen.get_size()).convert()
    background.blit(bg_img, bg_rect)

    cashout = CashOut("Cash Out $", (50, 20))
    game = GameState(screen)
    clock = pg.time.Clock()

    while game.running:
        clock.tick(60)

        for event in pg.event.get():
            if event.type == pg.QUIT:
                game.running = False
                break
            if event.type == pg.MOUSEBUTTONUP:
                if cashout.pressed():
                    game.running = False
                    break
            game.handle_event(event)

        game.update()

        screen.blit(background, (0, 0))
        cashout.draw(screen)
        game.draw()
        pg.display.flip()

    pg.quit()


if __name__ == "__main__":
    main()

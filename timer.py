from pygame.time import get_ticks


class Timer:
    """
    Class timer to set the screentime of banners
    after every round
    """
    def __init__(self, duration:int):
        self.active = False
        self.start_time = 0
        self.duration  = duration

    def activate(self):
        self.active = True
        self.start_time = get_ticks()

    def deactivate(self):
        self.active = False
        self.start_time = 0


    def update(self):
        if self.active:
            current_time  = get_ticks()
            if current_time - self.start_time >= self.duration:
                self.deactivate()
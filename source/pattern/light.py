import math
import random
import pwmio
from ledz.ledz import Ledz


COLOUR = (255, 128, 64)

class Light():
    def __init__(self, leds, white):
        self._leds = leds
        self._white = white
        

    def render(self, intensity):
        colour = tuple(int(channel * intensity) for channel in COLOUR)
        self._leds.fill( colour)
        self._leds.show()
        self._white.duty_cycle = 0
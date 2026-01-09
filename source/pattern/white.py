import math
import random
from ledz.ledz import Ledz


COLOUR = (0, 0, 0)

class White():
    def __init__(self, leds, white):
        self._leds = leds
        self._white = white        

    def render(self, intensity):
        self._leds.fill( COLOUR)
        self._leds.show()
        self._white.duty_cycle = int(intensity * 65535)
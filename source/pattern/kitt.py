import math
import random
import pwmio
from ledz.ledz import Ledz

SPEED = 0.4
FALLOFF = 0.95
COLOUR = (255,0,0)

class Kitt():
    def __init__(self, leds, white):
        self._leds = leds
        self._white = white

        self._pos = 0
        self._direction = 1
        self._intensities = [0 for _ in range(leds.columns)]

    def render(self, intensity=1):
        multiplier = intensity / 255
        columns = self._leds.columns
        for x, i in enumerate(self._intensities):
            self._intensities[x] *= FALLOFF
            if abs(self._pos-x) < 3:
                self._intensities[x] = 255
            
            colour = tuple(int(channel * i * multiplier) for channel in COLOUR)
            for y in range(self._leds.rows):
                self._leds.set(x,y, colour)
        
        self._pos += self._direction * SPEED
        if self._pos >= columns - 1 or self._pos <= 0:
            self._direction *= -1

        self._leds.show()
        self._white.duty_cycle = 0
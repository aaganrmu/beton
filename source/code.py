import board
import digitalio
import pwmio
from ledz.ledz import Ledz


from pattern.light import Light
from pattern.kitt import Kitt
from pattern.white import White

# setup pixel array
ledzpin = board.GP29
rows = 2
columns = 32
ledz = Ledz(rows, columns, ledzpin, brightness=1)

# setup white channel
white_pin = board.GP28
white = pwmio.PWMOut(white_pin)

# setup controller
control_pins= [board.GP0, board.GP1, board.GP2, board.GP3, board.GP4, board.GP5, board.GP6, board.GP7]
controlls = [digitalio.DigitalInOut(pin) for pin in control_pins]
for controll in controlls:
    controll.direction = digitalio.Direction.INPUT
    controll.pull = digitalio.Pull.UP

# Main loop

patterns = [White, Light, Kitt]
index = 0
old_index = -1

while True:
    index = 0
    for i, controll in enumerate(controlls[0:4]):
        if (not controll.value):
            index += 2**i
    index = index % len(patterns)   
    if index != old_index:
        print(f'Changing pattern from {old_index} to {index}')
        old_index = index    
        pattern = patterns[index](ledz, white)

    intensity = 0
    for i, controll in enumerate(controlls[4:8]):
        if (not controll.value):
            intensity += 2**i
    intensity = intensity/15
    
    pattern.render(intensity)
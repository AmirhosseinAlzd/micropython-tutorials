from machine import Pin
import neopixel
import time

N = 12
ring = neopixel.NeoPixel(Pin(4), N)
i = 0

while True:
    ring.fill((0, 0, 0))
    ring[i] = (0, 0, 80)
    ring.write()
    i = (i + 1) % N
    time.sleep_ms(80)

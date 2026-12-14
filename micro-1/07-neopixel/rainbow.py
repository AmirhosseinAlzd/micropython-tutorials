from machine import Pin
import neopixel
import time

N = 12
ring = neopixel.NeoPixel(Pin(4), N)

def wheel(pos):
    pos = pos % 256
    if pos < 85:
        return (255 - pos * 3, pos * 3, 0)
    if pos < 170:
        pos -= 85
        return (0, 255 - pos * 3, pos * 3)
    pos -= 170
    return (pos * 3, 0, 255 - pos * 3)

step = 0
while True:
    for i in range(N):
        r, g, b = wheel(i * 256 // N + step)
        ring[i] = (r // 4, g // 4, b // 4)
    ring.write()
    step = (step + 4) % 256
    time.sleep_ms(20)

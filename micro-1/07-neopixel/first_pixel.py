from machine import Pin
import neopixel

ring = neopixel.NeoPixel(Pin(4), 12)
ring[0] = (255, 0, 0)
ring.write()

from machine import Pin
import time

red = Pin(18, Pin.OUT)
yellow = Pin(5, Pin.OUT)
green = Pin(19, Pin.OUT)

def show(r, y, g, seconds):
    red.value(r)
    yellow.value(y)
    green.value(g)
    time.sleep(seconds)

while True:
    show(1, 0, 0, 5)
    show(1, 1, 0, 1)
    show(0, 0, 1, 4)
    show(0, 1, 0, 1)

from machine import Pin
import time

red = Pin(18, Pin.OUT)
green = Pin(19, Pin.OUT)

while True:
    red.on()
    green.off()
    time.sleep(0.4)
    red.off()
    green.on()
    time.sleep(0.4)

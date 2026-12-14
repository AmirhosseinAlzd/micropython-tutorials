from machine import Pin
import time

red = Pin(18, Pin.OUT)
blue = Pin(19, Pin.OUT)

def flash(led, times=3):
    for _ in range(times):
        led.on()
        time.sleep(0.06)
        led.off()
        time.sleep(0.06)

while True:
    flash(red)
    flash(blue)

# Blink with ticks_ms so the loop can do other work at the same time
from machine import Pin
import time

led = Pin(2, Pin.OUT)
interval = 500
last = time.ticks_ms()

while True:
    now = time.ticks_ms()
    if time.ticks_diff(now, last) >= interval:
        last = now
        led.value(not led.value())
    # other work can go here

# Interrupt: the press is caught even while the loop is busy
from machine import Pin
import time

button = Pin(15, Pin.IN, Pin.PULL_UP)
count = 0
last = 0

def on_press(pin):
    global count, last
    now = time.ticks_ms()
    if time.ticks_diff(now, last) > 200:   # debounce
        count += 1
        last = now

button.irq(trigger=Pin.IRQ_FALLING, handler=on_press)
while True:
    print("presses so far:", count)
    time.sleep(1)

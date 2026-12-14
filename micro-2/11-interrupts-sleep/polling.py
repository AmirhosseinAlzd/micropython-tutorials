# Polling: the loop must keep checking the button
from machine import Pin
import time

button = Pin(15, Pin.IN, Pin.PULL_UP)
count = 0
while True:
    if button.value() == 0:
        count += 1
        print("pressed", count)
        while button.value() == 0:
            time.sleep_ms(10)
    time.sleep(1)   # long work here -> short presses are missed

# Each press toggles the LED (with simple debounce)
from machine import Pin
import time

button = Pin(15, Pin.IN, Pin.PULL_UP)
led = Pin(2, Pin.OUT)
last_state = 1

while True:
    state = button.value()
    if last_state == 1 and state == 0:
        led.value(not led.value())
        time.sleep_ms(50)
    last_state = state
    time.sleep_ms(5)

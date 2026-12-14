from machine import Pin
import time

button = Pin(15, Pin.IN, Pin.PULL_UP)   # other leg of the button to GND
led = Pin(2, Pin.OUT)

while True:
    pressed = button.value() == 0
    led.value(pressed)
    time.sleep_ms(20)

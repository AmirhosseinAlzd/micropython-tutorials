# TCRT5000 IR line sensor: digital out on GPIO 34
from machine import Pin
import time

sensor = Pin(34, Pin.IN)
while True:
    print("black line" if sensor.value() else "white floor")
    time.sleep_ms(200)

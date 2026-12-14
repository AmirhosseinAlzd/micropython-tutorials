# SG90 servo: 50 Hz, pulse 0.5 ms (0 deg) to 2.5 ms (180 deg)
from machine import Pin, PWM
import time

servo = PWM(Pin(13), freq=50)

def angle(deg):
    deg = max(0, min(180, deg))
    pulse_us = 500 + deg * 2000 // 180
    servo.duty_ns(pulse_us * 1000)

while True:
    for d in (0, 90, 180, 90):
        angle(d)
        time.sleep(1)

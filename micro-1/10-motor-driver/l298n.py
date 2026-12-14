# L298N: ENA (PWM) 14, IN1 27, IN2 26
from machine import Pin, PWM
import time

ena = PWM(Pin(14), freq=1000, duty_u16=0)
in1 = Pin(27, Pin.OUT)
in2 = Pin(26, Pin.OUT)

def motor(speed):
    """speed from -100 (back) to 100 (forward), 0 stops"""
    speed = max(-100, min(100, speed))
    in1.value(speed > 0)
    in2.value(speed < 0)
    ena.duty_u16(abs(speed) * 65535 // 100)

for s in (40, 70, 100, 0, -60, 0):
    print("speed", s)
    motor(s)
    time.sleep(1.5)

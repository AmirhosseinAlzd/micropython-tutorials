# HC-SR04: TRIG 5, ECHO 18 (use a divider on ECHO, it is 5 V)
from machine import Pin, time_pulse_us
import time

trig = Pin(5, Pin.OUT, value=0)
echo = Pin(18, Pin.IN)

def distance_cm():
    trig.value(0)
    time.sleep_us(2)
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    t = time_pulse_us(echo, 1, 30000)
    if t < 0:
        return None
    return t * 0.0343 / 2

while True:
    d = distance_cm()
    print("out of range" if d is None else "%.1f cm" % d)
    time.sleep(0.3)

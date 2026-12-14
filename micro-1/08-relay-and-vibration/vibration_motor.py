# Coin vibration motor through a transistor, PWM controls the strength
from machine import Pin, PWM
import time

motor = PWM(Pin(27), freq=1000, duty_u16=0)

def buzz(ms=300, strength=100):
    motor.duty_u16(strength * 65535 // 100)
    time.sleep_ms(ms)
    motor.duty_u16(0)

def pulse(times=3):
    for _ in range(times):
        buzz(150)
        time.sleep_ms(100)

button = Pin(15, Pin.IN, Pin.PULL_UP)
while True:
    if button.value() == 0:
        pulse()
    time.sleep_ms(20)

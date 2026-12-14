from machine import Pin, PWM
import time

led = PWM(Pin(2), freq=1000)

while True:
    for duty in range(0, 65536, 1024):
        led.duty_u16(duty)
        time.sleep_ms(10)
    for duty in range(65535, -1, -1024):
        led.duty_u16(duty)
        time.sleep_ms(10)

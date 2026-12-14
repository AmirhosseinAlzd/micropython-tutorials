from machine import Pin, PWM
import time

buzzer = PWM(Pin(23), freq=1000, duty_u16=0)

def beep(freq=1000, ms=200):
    buzzer.freq(freq)
    buzzer.duty_u16(32768)
    time.sleep_ms(ms)
    buzzer.duty_u16(0)

beep()
time.sleep_ms(100)
beep(1500, 300)

from machine import Pin, PWM
import time

buzzer = PWM(Pin(23), freq=262, duty_u16=0)
NOTES = [262, 294, 330, 349, 392, 440, 494, 523]   # C4 .. C5

for f in NOTES:
    buzzer.freq(f)
    buzzer.duty_u16(32768)
    time.sleep_ms(300)
    buzzer.duty_u16(0)
    time.sleep_ms(50)

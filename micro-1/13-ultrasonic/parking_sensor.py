from machine import Pin, PWM, time_pulse_us
import time

trig = Pin(5, Pin.OUT, value=0)
echo = Pin(18, Pin.IN)
buzzer = PWM(Pin(23), freq=2000, duty_u16=0)

def distance_cm():
    trig.value(1)
    time.sleep_us(10)
    trig.value(0)
    t = time_pulse_us(echo, 1, 30000)
    return None if t < 0 else t * 0.0343 / 2

while True:
    d = distance_cm()
    if d is None or d > 100:
        buzzer.duty_u16(0)
        time.sleep_ms(200)
        continue
    buzzer.duty_u16(20000)
    time.sleep_ms(60)
    buzzer.duty_u16(0)
    time.sleep_ms(int(d * 8))   # closer -> faster beeps

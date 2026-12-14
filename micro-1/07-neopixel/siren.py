from machine import Pin, PWM
import neopixel
import time

ring = neopixel.NeoPixel(Pin(4), 12)
buzzer = PWM(Pin(23), freq=600, duty_u16=0)

while True:
    for color, freq in (((120, 0, 0), 600), ((0, 0, 120), 900)):
        ring.fill(color)
        ring.write()
        buzzer.freq(freq)
        buzzer.duty_u16(20000)
        time.sleep_ms(300)

# Runs on the ESP32: sends joystick and button state over USB serial
from machine import Pin, ADC
import time

x = ADC(Pin(34))
y = ADC(Pin(35))
for axis in (x, y):
    axis.atten(ADC.ATTN_11DB)
sw = Pin(32, Pin.IN, Pin.PULL_UP)
btn_a = Pin(15, Pin.IN, Pin.PULL_UP)

while True:
    print("%d,%d,%d,%d" % (x.read_u16(), y.read_u16(), 1 - sw.value(), 1 - btn_a.value()))
    time.sleep_ms(20)

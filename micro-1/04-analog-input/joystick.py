from machine import Pin, ADC
import time

x = ADC(Pin(34))
y = ADC(Pin(35))
for axis in (x, y):
    axis.atten(ADC.ATTN_11DB)
sw = Pin(32, Pin.IN, Pin.PULL_UP)

while True:
    print("x:", x.read_u16(), " y:", y.read_u16(), " pressed:", sw.value() == 0)
    time.sleep(0.1)

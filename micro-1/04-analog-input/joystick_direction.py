from machine import Pin, ADC
import time

x = ADC(Pin(34))
y = ADC(Pin(35))
for axis in (x, y):
    axis.atten(ADC.ATTN_11DB)

LOW, HIGH = 15000, 50000

def direction():
    vx, vy = x.read_u16(), y.read_u16()
    if vx < LOW:
        return "left"
    if vx > HIGH:
        return "right"
    if vy < LOW:
        return "up"
    if vy > HIGH:
        return "down"
    return "center"

last = None
while True:
    d = direction()
    if d != last:
        print(d)
        last = d
    time.sleep_ms(50)

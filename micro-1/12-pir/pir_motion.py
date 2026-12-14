from machine import Pin
import time

pir = Pin(13, Pin.IN)
led = Pin(2, Pin.OUT)

while True:
    if pir.value():
        led.on()
        print("Motion!")
        time.sleep(2)
    else:
        led.off()
    time.sleep_ms(100)

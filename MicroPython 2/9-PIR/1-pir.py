from machine import Pin
from time import sleep

motion = False

pir = Pin(15 ,Pin.IN)
led = Pin(4,Pin.OUT)

def pir_handler(pin):
    #print("ok")
    #led.on()
    #sleep(5)
    #led.off()
    global motion
    motion = True
    global interrupt_pin
    interrupt_pin = pin

pir.irq(handler=pir_handler,trigger=Pin.IRQ_RISING)

while True:
    if motion:
        led.value(1)
        print("LED TURN ON! Interrupt sent by:",interrupt_pin)
        sleep(1)
        led.value(0)
        motion = False





from machine import Pin,ADC
from time import sleep


Potentiometer = ADC(Pin(34))
Potentiometer.width(ADC.WIDTH_10BIT)
Potentiometer.atten(ADC.ATTN_11DB)

while True:

    led.value(not(button_state))
    
    Potentiometer_value = Potentiometer.read()
    print(Potentiometer_value)
    
    sleep(.1)
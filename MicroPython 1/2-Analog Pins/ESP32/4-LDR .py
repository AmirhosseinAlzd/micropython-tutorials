from machine import Pin,ADC
from time import sleep


LDR = ADC(Pin(34))
LDR.width(ADC.WIDTH_10BIT)
LDR.atten(ADC.ATTN_11DB)

while True:   
    LDR_value = LDR.read()
    print(LDR_value)
    
    sleep(.1)
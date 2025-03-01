from machine import Pin ,ADC
from time import sleep
Potentiometer = ADC(0)

while True:
    print(Potentiometer.read())
    sleep(.1) 
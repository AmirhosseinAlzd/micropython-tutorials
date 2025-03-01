from machine import Pin ,ADC
from time import sleep
Soil_Moisture = ADC(0)

while True:
    print(Soil_Moisture.read())
    sleep(.1) 
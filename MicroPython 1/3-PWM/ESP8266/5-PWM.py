from machine import Pin,ADC,PWM
from time import sleep


Potentiometer = ADC(0)


led_pwm = PWM(Pin(2) , 5000)

while True:
    
    Potentiometer_value = Potentiometer.read()
    print(Potentiometer_value)
    led_pwm.duty(Potentiometer_value)
    
    sleep(.1)
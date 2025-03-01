from machine import Pin, I2C
import ssd1306
from time import sleep

i2c = I2C(scl=Pin(5), sda=Pin(4))

oled_width = 128
oled_height = 64
oled = ssd1306.SSD1306_I2C(oled_width, oled_height, i2c)

button1 = Pin(0, Pin.IN, Pin.PULL_UP)
button2 = Pin(2, Pin.IN, Pin.PULL_UP)

name1 = "name1"
name2 = "name2"

while True:
    oled.fill(0)  
    if button1.value() == 0: 
        oled.text(name1, 10, 30)  
        oled.show()
        sleep(0.5)  


    elif button2.value() == 0: 
        oled.text(name2, 10, 30) 
        oled.show()
        sleep(0.5)  

    sleep(0.1) 

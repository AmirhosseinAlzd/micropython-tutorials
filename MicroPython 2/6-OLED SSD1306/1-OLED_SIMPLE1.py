from machine import Pin , I2C
import ssd1306
from time import sleep

i2c = I2C(scl = Pin(5) , sda = Pin(4))

oled_width = 128
oled_height = 64
oled = ssd1306.SSD1306_I2C(oled_width,oled_height,i2c)


while True:
    #oled.text('Amirhossein Alizadeh', 0 , 10 )
    #sleep(.3)
    #oled.show()
    #oled.fill(0)
    for i in range(25):
        oled.pixel(10 , 10+i , 1 )
        oled.pixel(25 , 10+i , 1 )
    for j in range(15):
        for m in range(35):
            oled.pixel(10+j , m , 1 )        
    oled.invert(1)
    oled.show()
        
    

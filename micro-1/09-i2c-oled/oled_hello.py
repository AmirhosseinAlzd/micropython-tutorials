# Copy lib/ssd1306.py to the board first
from machine import Pin, I2C
import ssd1306

i2c = I2C(0, scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

oled.fill(0)
oled.text("Hello!", 0, 0)
oled.text("MicroPython", 0, 16)
oled.rect(0, 40, 128, 24, 1)
oled.text("ESP32 + OLED", 8, 48)
oled.show()

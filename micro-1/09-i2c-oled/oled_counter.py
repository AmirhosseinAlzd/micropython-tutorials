from machine import Pin, I2C
import ssd1306
import time

oled = ssd1306.SSD1306_I2C(128, 64, I2C(0, scl=Pin(22), sda=Pin(21)))
button = Pin(15, Pin.IN, Pin.PULL_UP)
count = 0
last = 1

while True:
    state = button.value()
    if last == 1 and state == 0:
        count += 1
    last = state
    oled.fill(0)
    oled.text("Presses:", 0, 0)
    oled.text(str(count), 0, 20)
    oled.fill_rect(0, 40, min(count * 8, 128), 10, 1)
    oled.show()
    time.sleep_ms(30)

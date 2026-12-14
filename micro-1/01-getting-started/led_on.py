from machine import Pin

led = Pin(2, Pin.OUT)   # on-board LED of ESP32 DevKit
led.value(1)

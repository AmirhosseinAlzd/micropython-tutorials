# LED blinks while connecting and stays on when connected
from machine import Pin
import wifi

led = Pin(2, Pin.OUT)
wlan = wifi.connect(led=led)
print("IP:", wlan.ifconfig()[0])

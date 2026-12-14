# Relay module: IN pin to GPIO 26. Many modules are active LOW.
from machine import Pin
import time

relay = Pin(26, Pin.OUT, value=1)
ACTIVE_LOW = True

def set_relay(on):
    relay.value(0 if on == ACTIVE_LOW else 1)

while True:
    set_relay(True)
    time.sleep(2)
    set_relay(False)
    time.sleep(2)

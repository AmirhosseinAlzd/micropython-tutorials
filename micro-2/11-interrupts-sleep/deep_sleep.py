# Wake every 10 s or when the button (GPIO 33) is pressed
import machine
import esp32
from machine import Pin

if machine.reset_cause() == machine.DEEPSLEEP_RESET:
    print("woke up from deep sleep")
else:
    print("normal boot")

button = Pin(33, Pin.IN, Pin.PULL_UP)
esp32.wake_on_ext0(pin=button, level=esp32.WAKEUP_ALL_LOW)
print("sleeping...")
machine.deepsleep(10000)

# PIR on GPIO 33 wakes the board; it beeps, then sleeps again
import machine
import esp32
from machine import Pin, PWM
import time

pir = Pin(33, Pin.IN)
if machine.reset_cause() == machine.DEEPSLEEP_RESET:
    buzzer = PWM(Pin(23), freq=2500, duty_u16=30000)
    time.sleep(2)
    buzzer.deinit()

while pir.value():          # wait until the area is quiet
    time.sleep_ms(100)
esp32.wake_on_ext0(pin=pir, level=esp32.WAKEUP_ANY_HIGH)
machine.deepsleep()

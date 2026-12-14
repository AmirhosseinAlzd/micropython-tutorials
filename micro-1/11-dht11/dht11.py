import dht
from machine import Pin
import time

sensor = dht.DHT11(Pin(4))

while True:
    try:
        sensor.measure()
        print("Temp: %d C   Humidity: %d %%" % (sensor.temperature(), sensor.humidity()))
    except OSError:
        print("Sensor read failed")
    time.sleep(2)   # DHT11 needs at least 1 s between reads

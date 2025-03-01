from machine  import Pin
from time import sleep
import dht

sensor = dht.DHT11(Pin(0))

while True:
    try:
        sleep(.1)
        sensor.measure()
        temp = sensor.temperature()
        hum = sensor.humidity()
        temp_f = temp * (9/5) + 32.0
        print('Tempereture: %3.1f C' %temp)
        print('Humidity: %3.1f Percent' %hum)
        print('Tempereture Fahrenheit: %3.1f F' %temp_f)
    except OSError as e:
        print('Failed to read from sensore')
# Logs DHT11 readings to a CSV file on the board's flash
from machine import Pin
import dht
import os
import time

FILE = "weather.csv"
sensor = dht.DHT11(Pin(4))

if FILE not in os.listdir():
    with open(FILE, "w") as f:
        f.write("seconds,temperature,humidity\n")

start = time.time()
while True:
    try:
        sensor.measure()
        row = "%d,%d,%d\n" % (time.time() - start, sensor.temperature(), sensor.humidity())
        with open(FILE, "a") as f:
            f.write(row)
        print(row.strip())
    except OSError:
        print("read failed")
    time.sleep(60)

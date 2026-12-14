# DS18B20 on GPIO 4 with a 4.7k pull-up resistor
from machine import Pin
import onewire
import ds18x20
import time

ds = ds18x20.DS18X20(onewire.OneWire(Pin(4)))
roms = ds.scan()
print("Found", len(roms), "sensor(s)")

while True:
    ds.convert_temp()
    time.sleep_ms(750)
    for rom in roms:
        print("%.2f C" % ds.read_temp(rom))
    time.sleep(1)

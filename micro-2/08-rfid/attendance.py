# Attendance log: each card scan is saved with time since boot to attendance.csv
from machine import Pin, SPI
from mfrc522 import MFRC522
import time

NAMES = {"A1-B2-C3-D4": "Student 1"}

spi = SPI(1, baudrate=1000000, sck=Pin(18), mosi=Pin(23), miso=Pin(19))
reader = MFRC522(spi, cs=Pin(5, Pin.OUT), rst=Pin(22, Pin.OUT))
seen = set()

while True:
    stat, _ = reader.request(reader.REQIDL)
    if stat == reader.OK:
        stat, uid = reader.anticoll()
        if stat == reader.OK:
            key = "-".join("%02X" % b for b in uid[:4])
            if key not in seen:
                seen.add(key)
                name = NAMES.get(key, "unknown")
                with open("attendance.csv", "a") as f:
                    f.write("%d,%s,%s\n" % (time.time(), key, name))
                print("present:", name)
    time.sleep_ms(100)

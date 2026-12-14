# Only known cards open the lock (relay on GPIO 26)
from machine import Pin, SPI
from mfrc522 import MFRC522
import time

ALLOWED = {"A1-B2-C3-D4"}   # put your card UIDs here (see read_card.py)

spi = SPI(1, baudrate=1000000, sck=Pin(18), mosi=Pin(23), miso=Pin(19))
reader = MFRC522(spi, cs=Pin(5, Pin.OUT), rst=Pin(22, Pin.OUT))
lock = Pin(26, Pin.OUT, value=0)

def read_uid():
    stat, _ = reader.request(reader.REQIDL)
    if stat != reader.OK:
        return None
    stat, uid = reader.anticoll()
    return "-".join("%02X" % b for b in uid[:4]) if stat == reader.OK else None

while True:
    uid = read_uid()
    if uid:
        if uid in ALLOWED:
            print(uid, "-> open")
            lock.on()
            time.sleep(3)
            lock.off()
        else:
            print(uid, "-> denied")
            time.sleep(1)
    time.sleep_ms(50)

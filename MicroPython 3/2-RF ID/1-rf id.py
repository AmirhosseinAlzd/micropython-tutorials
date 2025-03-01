from time import sleep_ms
from machine import Pin, SPI
from mfrc522 import MFRC522

# SPI init
sck = Pin(14, Pin.OUT)
mosi = Pin(13, Pin.OUT)
miso = Pin(12, Pin.OUT)
spi = SPI(baudrate=100000, polarity=0, phase=0, sck=sck, mosi=mosi, miso=miso)
sda = Pin(15, Pin.OUT)
rst = Pin(2, Pin.OUT)

# Valid card UIDs (Example UIDs, change as needed)
valid_card_uids = [
    "0xf5f810a6",  # Sample UID 1
    "0x46edc659",  # Sample UID 2
]

def check_card(uid):
    if uid in valid_card_uids:
        print("Access Granted! UID:", uid)
    else:
        print("Access Denied! UID:", uid)

print("Place your RFID card near the reader...")

try:
    while True:
        rdr = MFRC522(spi, sda, rst)
        uid = ""
        stat, tag_type = rdr.request(rdr.REQIDL)
        if stat == rdr.OK:
            stat, raw_uid = rdr.anticoll()
            if stat == rdr.OK:
                uid = "0x%02x%02x%02x%02x" % (raw_uid[0], raw_uid[1], raw_uid[2], raw_uid[3])
                check_card(uid)
                sleep_ms(1000)  # Wait 1 second before reading again

except KeyboardInterrupt:
    print("Program stopped.")
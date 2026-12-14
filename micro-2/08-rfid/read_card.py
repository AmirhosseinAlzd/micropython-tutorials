# RC522 on SPI: SCK 18, MOSI 23, MISO 19, SDA(CS) 5, RST 22. Copy lib/mfrc522.py first.
from machine import Pin, SPI
from mfrc522 import MFRC522
import time

spi = SPI(1, baudrate=1000000, sck=Pin(18), mosi=Pin(23), miso=Pin(19))
reader = MFRC522(spi, cs=Pin(5, Pin.OUT), rst=Pin(22, Pin.OUT))
print("Hold a card near the reader")

while True:
    stat, _ = reader.request(reader.REQIDL)
    if stat == reader.OK:
        stat, uid = reader.anticoll()
        if stat == reader.OK:
            print("Card UID:", "-".join("%02X" % b for b in uid[:4]))
            time.sleep(1)
    time.sleep_ms(50)

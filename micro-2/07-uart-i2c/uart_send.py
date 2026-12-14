# Board A TX(17) -> Board B RX(16), and connect GND to GND
from machine import UART
import time

uart = UART(2, baudrate=9600, tx=17, rx=16)
n = 0
while True:
    uart.write("message %d\n" % n)
    n += 1
    time.sleep(1)

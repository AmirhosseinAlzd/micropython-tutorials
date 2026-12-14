from machine import UART
import time

uart = UART(2, baudrate=9600, tx=17, rx=16)
while True:
    if uart.any():
        line = uart.readline()
        if line:
            print("received:", line.decode().strip())
    time.sleep_ms(10)

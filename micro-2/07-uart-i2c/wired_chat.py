# Same code on both boards: type in the REPL, read the other board's messages
from machine import UART
import sys
import select

uart = UART(2, baudrate=9600, tx=17, rx=16)
poll = select.poll()
poll.register(sys.stdin, select.POLLIN)
typed = ""

print("Type a message and press Enter")
while True:
    if uart.any():
        msg = uart.readline()
        if msg:
            print("friend:", msg.decode().strip())
    if poll.poll(0):
        ch = sys.stdin.read(1)
        if ch in "\r\n":
            if typed:
                uart.write(typed + "\n")
                print("me:", typed)
                typed = ""
        else:
            typed += ch

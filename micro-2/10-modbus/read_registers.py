from machine import UART, Pin
from modbus_rtu import ModbusRTU
import time

bus = ModbusRTU(UART(2, baudrate=9600, tx=17, rx=16), Pin(4, Pin.OUT))

while True:
    try:
        print("registers 0..3:", bus.read_holding(slave=1, addr=0, count=4))
    except OSError as err:
        print("error:", err)
    time.sleep(1)

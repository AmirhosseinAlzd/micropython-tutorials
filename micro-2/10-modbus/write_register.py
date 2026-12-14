from machine import UART, Pin
from modbus_rtu import ModbusRTU

bus = ModbusRTU(UART(2, baudrate=9600, tx=17, rx=16), Pin(4, Pin.OUT))
bus.write_single(slave=1, addr=10, value=1)   # e.g. turn on output 10 of the device
print("written")

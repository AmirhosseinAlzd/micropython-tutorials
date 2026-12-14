# Minimal Modbus RTU master over RS485 (MAX485: DE/RE on GPIO 4)
from machine import UART, Pin
import struct
import time


def crc16(data):
    crc = 0xFFFF
    for b in data:
        crc ^= b
        for _ in range(8):
            crc = (crc >> 1) ^ 0xA001 if crc & 1 else crc >> 1
    return struct.pack("<H", crc)


class ModbusRTU:
    def __init__(self, uart, de_pin):
        self.uart = uart
        self.de = de_pin
        self.de.value(0)

    def _transfer(self, frame, expect):
        frame += crc16(frame)
        while self.uart.any():
            self.uart.read()
        self.de.value(1)
        self.uart.write(frame)
        time.sleep_us(len(frame) * 1200)
        self.de.value(0)
        deadline = time.ticks_add(time.ticks_ms(), 500)
        resp = b""
        while len(resp) < expect and time.ticks_diff(deadline, time.ticks_ms()) > 0:
            if self.uart.any():
                resp += self.uart.read()
        if len(resp) < 5 or crc16(resp[:-2]) != resp[-2:]:
            raise OSError("no or bad response")
        if resp[1] & 0x80:
            raise OSError("modbus exception %d" % resp[2])
        return resp

    def read_holding(self, slave, addr, count=1):
        resp = self._transfer(struct.pack(">BBHH", slave, 3, addr, count), 5 + 2 * count)
        return list(struct.unpack(">%dH" % count, resp[3:3 + 2 * count]))

    def write_single(self, slave, addr, value):
        self._transfer(struct.pack(">BBHH", slave, 6, addr, value), 8)

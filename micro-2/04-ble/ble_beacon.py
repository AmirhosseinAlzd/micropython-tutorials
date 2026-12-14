# Advertise a name that phones can see in any BLE scanner app (e.g. nRF Connect)
import bluetooth
import struct
import time

ble = bluetooth.BLE()
ble.active(True)

def adv_payload(name):
    name = name.encode()
    flags = struct.pack("BBB", 2, 0x01, 0x06)
    return flags + struct.pack("BB", len(name) + 1, 0x09) + name

ble.gap_advertise(100000, adv_data=adv_payload("ESP32-Shop"))
print("Advertising as ESP32-Shop")
while True:
    time.sleep(1)
